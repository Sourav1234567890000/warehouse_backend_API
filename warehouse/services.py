# Business rules for the warehouse. Views call these functions.
from datetime import timedelta

from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from warehouse.models import Item, OccupancyHistory, Pallet, StorageLocation


# atomic: if any step fails, every database change is rolled back
@transaction.atomic
def load_pallet(data):
    # Lock this row until the transaction ends (works on Postgres, not SQLite),
    # so a second request must wait before checking the same slot
    destination = StorageLocation.objects.select_for_update().filter(
        location_code=data["destination"]
    ).first()

    # Check everything BEFORE creating or changing anything
    if destination is None:
        raise ValidationError({"destination": "Destination does not exist."})

    if destination.is_transfer_point:
        raise ValidationError({"destination": "Cannot load a pallet into the transfer point."})

    if destination.pallet is not None:
        raise ValidationError({"destination": "This location is already occupied."})

    if Pallet.objects.filter(pallet_number=data["pallet_number"]).exists():
        raise ValidationError({"pallet_number": "This pallet number already exists."})

    if Pallet.objects.filter(barcode=data["barcode"]).exists():
        raise ValidationError({"barcode": "This barcode already exists."})

    # The item is created first because the pallet refers to it
    item = Item.objects.create(
        name=data["item_name"],
        product_type=data["product_type"],
    )

    pallet = Pallet.objects.create(
        pallet_number=data["pallet_number"],
        barcode=data["barcode"],
        item=item,
        quantity=data["quantity"],
    )

    # Put the pallet into the slot
    destination.pallet = pallet
    destination.save(update_fields=["pallet"])

    # Keep today's chart value current
    create_daily_occupancy_snapshot()
    return pallet


# select_for_update must run inside a transaction
@transaction.atomic
def unload_pallet(data):
    # Lock the row so two users can't unload it at once
    location = StorageLocation.objects.select_for_update().filter(
        location_code=data["location_code"]
    ).first()

    if location is None:
        raise ValidationError({"location_code": "Location does not exist."})

    if location.is_transfer_point:
        raise ValidationError({"location_code": "Cannot unload from the transfer point."})

    if location.pallet is None:
        raise ValidationError({"location_code": "This location is already empty."})

    # Keep the pallet record, but mark it as out of stock
    pallet = location.pallet
    pallet.status = "UNLOADED"
    pallet.save(update_fields=["status"])

    # Free the slot
    location.pallet = None
    location.save(update_fields=["pallet"])

    create_daily_occupancy_snapshot()
    return pallet


def get_occupancy_stats():
    # A1 is the transfer point, so it isn't counted as capacity
    storage = StorageLocation.objects.filter(is_transfer_point=False)

    return {
        "total_locations": storage.count(),
        "occupied_locations": storage.filter(pallet__isnull=False).count(),
        "free_locations": storage.filter(pallet__isnull=True).count(),
    }


def create_daily_occupancy_snapshot():
    # One row per date: update today's row, or create it.
    # So a day's value is the state after its last load or unload
    stats = get_occupancy_stats()

    snapshot, _ = OccupancyHistory.objects.update_or_create(
        snapshot_date=timezone.localdate(),
        defaults={
            "occupied_locations": stats["occupied_locations"],
            "free_locations": stats["free_locations"],
        },
    )
    return snapshot


def get_occupancy_history():
    # Today plus the six previous days, oldest first
    today = timezone.localdate()

    return OccupancyHistory.objects.filter(
        snapshot_date__range=(today - timedelta(days=6), today)
    ).order_by("snapshot_date")