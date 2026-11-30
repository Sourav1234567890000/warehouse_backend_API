from django.urls import path
from .views import WarehouseLocationView, ShuttleStatusView, LoadPalletView, UnloadPalletView
from .views import OccupancyHistoryView, OccupancyStatsView
urlpatterns = [
    path("locations/", WarehouseLocationView.as_view(), name="warehouse-locations"),
    path("shuttle/", ShuttleStatusView.as_view(), name="shuttle-status"),
    path("load/", LoadPalletView.as_view(), name="load-pallet"),
    path("unload/", UnloadPalletView.as_view(), name="unload-pallet"),
    path("dashboard/occupancy/", OccupancyStatsView.as_view(), name="occupancy-stats"),
    path("dashboard/history/",OccupancyHistoryView.as_view(),name="occupancy-history"
),
]