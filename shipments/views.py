from __future__ import annotations

from django.db.models import Count, QuerySet
from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response
from rest_framework.views import APIView

from rbac.permissions import IsGovOfficial, IsOwnerOrReadOnly, IsSectorAgent
from shipments.models import Shipment
from shipments.serializers import ShipmentSerializer
from users.models import User


class ShipmentListCreateView(generics.ListCreateAPIView):
    serializer_class = ShipmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self) -> QuerySet[Shipment]:
        user = self.request.user
        if user.role == User.ROLE_GOV_OFFICIAL:
            return Shipment.objects.all()
        if user.role == User.ROLE_SECTOR_AGENT:
            return Shipment.objects.filter(sector=user.sector)
        return Shipment.objects.filter(owner=user)

    def perform_create(self, serializer):
        if not self.request.user.is_verified:
            raise PermissionDenied("User not verified")
        serializer.save(owner=self.request.user, sector=self.request.user.sector)


class ShipmentDetailView(generics.RetrieveAPIView):
    queryset = Shipment.objects.all()
    serializer_class = ShipmentSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]


class GovManifestsView(APIView):
    permission_classes = [IsGovOfficial]

    def get(self, request):
        shipments = Shipment.objects.all()
        serializer = ShipmentSerializer(shipments, many=True, context={"request": request})
        return Response(serializer.data)


class SectorStatsView(APIView):
    permission_classes = [IsSectorAgent]

    def get(self, request):
        shipments = Shipment.objects.filter(sector=request.user.sector)
        data = shipments.values("sector").annotate(total=Count("id"))
        return Response({"sector": request.user.sector, "total_shipments": data[0]["total"] if data else 0})
