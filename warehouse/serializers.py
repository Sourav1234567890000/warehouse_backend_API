from rest_framework import serializers
from .models import Item, Pallet, StorageLocation,Shuttle,OccupancyHistory

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = "__all__"
        
class PalletSerializer(serializers.ModelSerializer):
    item = ItemSerializer(read_only=True)

    class Meta:
        model = Pallet
        fields = "__all__"
    
class StorageLocationSerializer(serializers.ModelSerializer):
    pallet = PalletSerializer(read_only=True)
    is_occupied = serializers.SerializerMethodField()

    class Meta:
        model = StorageLocation
        fields = [
            "id",
            "location_code",
            "row",
            "column",
            "is_transfer_point",
            "is_occupied",
            "pallet"
        ]

    def get_is_occupied(self, obj):
        return obj.pallet is not None
    
class ShuttleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shuttle
        fields = ["id", "shuttle_number", "status", "battery_level"]
        
class LoadPalletSerializer(serializers.Serializer):
    pallet_number = serializers.CharField(required=True)
    barcode = serializers.CharField(required=True)
    item_name = serializers.CharField(required=True)
    product_type = serializers.CharField(required=True)
    quantity = serializers.IntegerField(min_value=1)
    destination = serializers.CharField(required=True)   
    
class UnloadPalletSerializer(serializers.Serializer):
    location_code = serializers.CharField()

class OccupancyStatsSerializer(serializers.Serializer):
     # Total number of storage locations, excluding A1
    total_locations = serializers.IntegerField()

    # Number of locations currently occupied by pallets
    occupied_locations = serializers.IntegerField()

    # Number of locations currently available
    free_locations = serializers.IntegerField()
    
class OccupancyHistorySerializer(serializers.ModelSerializer):

    class Meta:
        model = OccupancyHistory
        fields = [
            "snapshot_date",
            "occupied_locations",
            "free_locations",
        ]