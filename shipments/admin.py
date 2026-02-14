from django.contrib import admin

from shipments.models import Shipment


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ("id", "owner", "sector", "destination", "created_at")
