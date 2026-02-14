from django.urls import path

from shipments import views

urlpatterns = [
    path("shipments/", views.ShipmentListCreateView.as_view()),
    path("shipments/<int:pk>/", views.ShipmentDetailView.as_view()),
    path("gov/manifests/", views.GovManifestsView.as_view()),
    path("ops/sector-stats/", views.SectorStatsView.as_view()),
]
