from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import StorageLocation, Shuttle

from accounts.permissions import IsAdminOrTechnician, IsAdminOrAuditor
from .services import load_pallet, get_occupancy_stats, unload_pallet, get_occupancy_history
from .serializers import StorageLocationSerializer, ShuttleSerializer, UnloadPalletSerializer,LoadPalletSerializer
from .serializers import OccupancyHistorySerializer, OccupancyStatsSerializer
class WarehouseLocationView(APIView):

    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        locations = StorageLocation.objects.all().order_by("row", "column")
        serializer = StorageLocationSerializer(locations, many=True)

        return Response(serializer.data)
    
class ShuttleStatusView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        shuttle = Shuttle.objects.all()
        serializer = ShuttleSerializer(shuttle, many=True)

        return Response(serializer.data)
    
class LoadPalletView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrTechnician]
    
    def post(self, request):
        serializer = LoadPalletSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        pallet = load_pallet(serializer.validated_data)
        
        return Response(
            {
                "success": True,
                "message": "Pallet loaded successfully.",
                "pallet_id": pallet.id
            },
            status=201
    )

class UnloadPalletView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrTechnician]
    
    def post(self, request):
        serializer = UnloadPalletSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        unload_pallet(serializer.validated_data)
        
        return Response(
            {
            "success" : True,
            "message" : "Pallet unloaded successfully",
            },
            status=200
        )

class OccupancyStatsView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrAuditor]

    def get(self, request):

        # Get current warehouse occupancy statistics
        stats = get_occupancy_stats()

        # Serialize the calculated statistics
        serializer = OccupancyStatsSerializer(stats)

        return Response(serializer.data)
    
class OccupancyHistoryView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrAuditor]

    def get(self, request):

        # Retrieve occupancy snapshots from the last 7 days
        history = get_occupancy_history()

        # Serialize the historical records
        serializer = OccupancyHistorySerializer(history, many=True)

        return Response(serializer.data)