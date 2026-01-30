import asyncio
from typing import List

from asgiref.sync import sync_to_async
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics, filters
from django.core.cache import cache

from .models import Shipment, ShipmentLog
from .serializers import ShipmentSerializer, ShipmentLogSerializer


async def mock_send_sms(phone: str, message: str) -> bool:
    # simulate external gateway latency
    await asyncio.sleep(0.3)
    return True


@sync_to_async
def create_log(shipment: Shipment, status_text: str, note: str = '') -> ShipmentLog:
    return ShipmentLog.objects.create(shipment=shipment, status=status_text, note=note)


@sync_to_async
def update_shipment_status(shipment: Shipment, new_status: str):
    shipment.status = new_status
    shipment.save()


class ShipmentListView(generics.ListAPIView):
    queryset = Shipment.objects.all().order_by('-created_at')
    serializer_class = ShipmentSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['tracking_code', 'destination']
    filterset_fields = ['status', 'destination']


class ShipmentTrackingView(APIView):
    def get(self, request, pk):
        logs = ShipmentLog.objects.filter(shipment_id=pk).order_by('-timestamp')
        return Response(ShipmentLogSerializer(logs, many=True).data)


class UpdateStatusView(APIView):
    async def post(self, request, pk):
        # non-blocking status update + notification
        new_status = request.data.get('status')
        if not new_status:
            return Response({'error': 'status required'}, status=400)
        try:
            shipment = await sync_to_async(Shipment.objects.get)(pk=pk)
        except Shipment.DoesNotExist:
            return Response({'error': 'not found'}, status=404)

        async def process():
            await update_shipment_status(shipment, new_status)
            await create_log(shipment, new_status, note='Updated via API')
            # mock notify
            await mock_send_sms('+250788000000', f'Shipment {shipment.tracking_code} status {new_status}')

        asyncio.create_task(process())
        return Response({'message': 'processing', 'status': 'queued'})


class BatchUpdateView(APIView):
    def post(self, request):
        tracking_list: List[str] = request.data.get('tracking_codes', [])
        status_text = request.data.get('status', 'IN_TRANSIT')
        # queue background processing by returning a task id
        task_id = 'task_{}'.format(hash(tuple(tracking_list)) & 0xffff)

        async def process_batch(codes: List[str]):
            for code in codes:
                try:
                    shipment = await sync_to_async(Shipment.objects.get)(tracking_code=code)
                    await update_shipment_status(shipment, status_text)
                    await create_log(shipment, status_text, note='Batch update')
                    try:
                        await mock_send_sms('+250788000000', f'{code} -> {status_text}')
                    except Exception:
                        # continue even if SMS fails
                        pass
                except Exception:
                    continue

        asyncio.create_task(process_batch(tracking_list))
        return Response({'message': f'Processing started for {len(tracking_list)} shipments.', 'task_id': task_id, 'status': 'queued'})


class TariffsView(APIView):
    def get(self, request):
        cached = cache.get('tariffs')
        headers = {}
        if cached:
            headers['X-Cache-Hit'] = 'TRUE'
            headers['Cache-Control'] = 'public, max-age=3600'
            return Response(cached, headers=headers)
        # fallback compute tariffs
        data = {
            'cached_at': '2026-01-18 10:00:00',
            'rates': {
                'zone_1_base': 1500,
                'zone_2_kg_rate': 200,
            }
        }
        cache.set('tariffs', data, timeout=60 * 60)
        headers['X-Cache-Hit'] = 'FALSE'
        headers['Cache-Control'] = 'public, max-age=3600'
        return Response(data, headers=headers)


class PriceCalculateView(APIView):
    def post(self, request):
        """Calculate price using cached tariffs and incoming payload."""
        payload = request.data
        weight = float(payload.get('weight_kg', 0))
        destination = payload.get('destination', '')

        tariffs = cache.get('tariffs')
        if not tariffs:
            # compute and set default tariffs if missing
            tariffs = {
                'cached_at': '2026-01-18 10:00:00',
                'rates': {'zone_1_base': 1500, 'zone_2_kg_rate': 200, 'zone_3_kg_rate': 500}
            }
            cache.set('tariffs', tariffs, timeout=60 * 60)

        # determine zone (simplified)
        if 'Kigali' in destination or 'kigali' in destination.lower():
            zone = 1
        elif destination:
            zone = 2
        else:
            zone = 3

        rates = tariffs['rates']
        if zone == 1:
            total = rates.get('zone_1_base', 1500) + max(0, weight - 1) * rates.get('zone_2_kg_rate', 200)
        elif zone == 2:
            total = rates.get('zone_2_kg_rate', 200) * weight
        else:
            total = rates.get('zone_3_kg_rate', 500) * weight

        return Response({'zone': zone, 'weight_kg': weight, 'total': total})


class ClearTariffsCacheView(APIView):
    def post(self, request):
        cache.delete('tariffs')
        return Response({'cleared': True})
