from django.contrib import admin
from .models import Shipment, ShipmentLog


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'tracking_code', 'origin', 'destination', 'status', 'created_at')
    search_fields = ('tracking_code', 'destination')


@admin.register(ShipmentLog)
class ShipmentLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'shipment', 'status', 'timestamp')
    search_fields = ('shipment__tracking_code',)
