from django.db import transaction
from rest_framework.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta
from warehouse.models import OccupancyHistory

from warehouse.models import Item, Pallet, StorageLocation


@transaction.atomic
def load_pallet(data):

    # 1. Check whether the destination exists
    destination = StorageLocation.objects.select_for_update().filter(
        location_code=data["destination"]
    ).first()

    if destination is None:
        raise ValidationError({
            "destination": "Destination does not exist."
        })

    # 2. A1 is a transfer point, not a storage location
    if destination.is_transfer_point:
        raise ValidationError({
            "destination": "Cannot load a pallet into the transfer point."
        })

    # 3. Check whether the destination is already occupied
    if destination.pallet is not None:
        raise ValidationError({
            "destination": "This location is already occupied."
        })

    # 4. Check for duplicate pallet number
    if Pallet.objects.filter(
        pallet_number=data["pallet_number"]
    ).exists():
        raise ValidationError({
            "pallet_number": "This pallet number already exists."
        })

    # 5. Check for duplicate barcode
    if Pallet.objects.filter(
        barcode=data["barcode"]
    ).exists():
        raise ValidationError({
            "barcode": "This barcode already exists."
        })

    # 6. Create the item
    item = Item.objects.create(
        name=data["item_name"],
        product_type=data["product_type"]
    )

    # 7. Create the pallet
    pallet = Pallet.objects.create(
        pallet_number=data["pallet_number"],
        barcode=data["barcode"],
        item=item,
        quantity=data["quantity"]
    )

    # 8. Assign the pallet to the destination
    destination.pallet = pallet
    destination.save(update_fields=["pallet"])

    return pallet


def unload_pallet(data):

    # 1. Find the storage location
    location = StorageLocation.objects.select_for_update().filter(
        location_code=data["location_code"]
    ).first()

    # 2. Check whether location exists
    if location is None:
        raise ValidationError({
            "location_code": "Location does not exist."
        })

    # 3. Prevent unloading from A1
    if location.is_transfer_point:
        raise ValidationError({
            "location_code": "Cannot unload from the transfer point."
        })

    # 4. Check whether location contains a pallet
    if location.pallet is None:
        raise ValidationError({
            "location_code": "This location is already empty."
        })

    # 5. Get the pallet
    pallet = location.pallet

    # 6. Update pallet status
    pallet.status = "UNLOADED"
    pallet.save(update_fields=["status"])

    # 7. Clear the location
    location.pallet = None
    location.save(update_fields=["pallet"])

    return pallet

def get_occupancy_stats():

    # Exclude A1 because it is a transfer point, not a storage location
    storage_locations = StorageLocation.objects.filter(
        is_transfer_point=False
    )

    # Calculate the total storage capacity
    total_locations = storage_locations.count()

    # Count locations that currently have a pallet assigned
    occupied_locations = storage_locations.filter(
        pallet__isnull=False
    ).count()

    # Count locations that do not have a pallet assigned
    free_locations = storage_locations.filter(
        pallet__isnull=True
    ).count()

    # Return the current warehouse occupancy statistics
    return {
        "total_locations": total_locations,
        "occupied_locations": occupied_locations,
        "free_locations": free_locations,
    }

def create_daily_occupancy_snapshot():

    # Get the current warehouse occupancy statistics
    stats = get_occupancy_stats()

    # Get today's date
    today = timezone.localdate()

    # Create today's snapshot or update it if one already exists
    snapshot, created = OccupancyHistory.objects.update_or_create(
        snapshot_date=today,
        defaults={
            "occupied_locations": stats["occupied_locations"],
            "free_locations": stats["free_locations"],
        }
    )

    # Return the saved snapshot
    return snapshot

def get_occupancy_history():

    # Get today's date using the configured warehouse timezone
    today = timezone.localdate()

    # Calculate the date 6 days before today
    start_date = today - timedelta(days=6)

    # Retrieve daily snapshots for the last 7 calendar days
    history = OccupancyHistory.objects.filter(
        snapshot_date__gte=start_date,
        snapshot_date__lte=today
    ).order_by("snapshot_date")

    return history