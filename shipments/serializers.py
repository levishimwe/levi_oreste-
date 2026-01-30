from rest_framework import serializers
from .models import Shipment, ShipmentLog


class ShipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shipment
        fields = ('id', 'tracking_code', 'origin', 'destination', 'status', 'weight_kg', 'created_at')


class ShipmentLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShipmentLog
        fields = ('id', 'shipment', 'status', 'note', 'timestamp')
