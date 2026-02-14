from __future__ import annotations

from rest_framework import serializers

from shipments.models import Shipment
from users.models import User


class ShipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shipment
        fields = [
            "id",
            "owner",
            "sector",
            "destination",
            "manifest",
            "price",
            "cargo_value",
            "tax_id",
            "created_at",
        ]
        read_only_fields = ["owner", "created_at"]
        extra_kwargs = {
            "tax_id": {"help_text": "Sensitive: encrypted at rest"},
            "manifest": {"help_text": "Sensitive: audit logged on access"},
        }

    def to_representation(self, instance):
        data = super().to_representation(instance)
        user = self.context["request"].user
        if user.role == User.ROLE_DRIVER:
            data.pop("price", None)
            data.pop("cargo_value", None)
            data.pop("tax_id", None)
        return data
