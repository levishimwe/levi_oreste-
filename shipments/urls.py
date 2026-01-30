from django.urls import path
from .views import (
    ShipmentListView,
    ShipmentTrackingView,
    UpdateStatusView,
    BatchUpdateView,
    TariffsView,
    ClearTariffsCacheView,
    PriceCalculateView,
)

urlpatterns = [
    path('shipments/', ShipmentListView.as_view(), name='shipments-list'),
    path('shipments/<int:pk>/tracking/', ShipmentTrackingView.as_view(), name='shipment-tracking'),
    path('shipments/<int:pk>/update-status/', UpdateStatusView.as_view(), name='shipment-update-status'),
    path('shipments/batch-update/', BatchUpdateView.as_view(), name='shipments-batch-update'),
    path('pricing/tariffs/', TariffsView.as_view(), name='pricing-tariffs'),
    path('pricing/calculate/', PriceCalculateView.as_view(), name='pricing-calculate'),
    path('admin/cache/clear-tariffs/', ClearTariffsCacheView.as_view(), name='clear-tariffs'),
]
from django.urls import path
from .views import ShipmentListView, ShipmentTrackingView, UpdateStatusView, BatchUpdateView, TariffsView, ClearTariffsCacheView

urlpatterns = [
    path('shipments/', ShipmentListView.as_view(), name='shipments-list'),
    path('shipments/<int:pk>/tracking/', ShipmentTrackingView.as_view(), name='shipment-tracking'),
    path('shipments/<int:pk>/update-status/', UpdateStatusView.as_view(), name='update-status'),
    path('shipments/batch-update/', BatchUpdateView.as_view(), name='batch-update'),
    path('pricing/tariffs/', TariffsView.as_view(), name='tariffs'),
    path('admin/cache/clear-tariffs/', ClearTariffsCacheView.as_view(), name='clear-tariffs'),
]
