from django.db import models
from django.utils import timezone


class Shipment(models.Model):
    tracking_code = models.CharField(max_length=64, unique=True)
    origin = models.CharField(max_length=128)
    destination = models.CharField(max_length=128)
    status = models.CharField(max_length=64, default='PENDING')
    weight_kg = models.FloatField(default=0.0)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.tracking_code


class ShipmentLog(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE, related_name='logs')
    status = models.CharField(max_length=64)
    note = models.TextField(blank=True)
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.shipment.tracking_code} @ {self.timestamp} -> {self.status}"
