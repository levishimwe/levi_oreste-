from rest_framework import serializers

from privacy.models import AuditLog


class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = ["id", "user", "action", "object_id", "path", "created_at"]
