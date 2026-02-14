from __future__ import annotations

from django.contrib.auth import get_user_model
from django.db.models import QuerySet
from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from privacy.models import AuditLog
from shipments.models import Shipment
from shipments.serializers import ShipmentSerializer
from privacy.serializers import AuditLogSerializer

User = get_user_model()


class MyDataView(APIView):
    def get(self, request):
        user = request.user
        shipments = Shipment.objects.filter(owner=user)
        shipment_data = ShipmentSerializer(
            shipments, many=True, context={"request": request}
        ).data
        data = {
            "user": {
                "username": user.username,
                "email": user.email,
                "phone_number": user.phone_number,
                "role": user.role,
                "sector": user.sector,
                "consent_version": user.consent_version,
                "consent_at": user.consent_at,
            },
            "verification": {
                "is_verified": user.is_verified,
                "phone_verified": user.phone_verified,
                "nid_verified": user.nid_verified,
            },
            "shipments": shipment_data,
        }
        return Response(data)


class AnonymizeView(APIView):
    def post(self, request):
        user = request.user
        user.username = f"redacted-{user.id}"
        user.email = ""
        user.phone_number = "Redacted"
        user.nid_number = "Redacted"
        user.tax_id = "Redacted"
        user.first_name = "Redacted"
        user.last_name = "Redacted"
        user.is_active = False
        user.save()
        return Response({"detail": "Account anonymized"})


class ConsentHistoryView(APIView):
    def get(self, request):
        return Response(
            {
                "consent_version": request.user.consent_version,
                "consent_at": request.user.consent_at,
            }
        )


class AuditLogsView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        logs: QuerySet[AuditLog] = AuditLog.objects.all()
        serializer = AuditLogSerializer(logs, many=True)
        return Response(serializer.data)


class ComplianceReportView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        from django.utils import timezone

        total_users = User.objects.count()
        verified_users = User.objects.filter(is_verified=True).count()
        total_audit_logs = AuditLog.objects.count()
        return Response(
            {
                "total_users": total_users,
                "verified_users": verified_users,
                "audit_log_entries": total_audit_logs,
                "generated_at": timezone.now(),
            }
        )
