from django.db import models

# Create your models here.

class Item(models.Model):
    name = models.CharField(max_length=100)
    product_type = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    

class Pallet(models.Model):
    pallet_number = models.CharField(max_length=50, unique=True)
    barcode = models.CharField(max_length=100, unique=True)
    item = models.ForeignKey(Item, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    status = models.CharField(
        max_length=20,
        choices=[
            ("IN_STOCK", "In Stock"),
            ("UNLOADED", "Unloaded"),
        ],
        default="IN_STOCK"
    )

class StorageLocation(models.Model):
    location_code = models.CharField(max_length=2, unique=True)
    row = models.PositiveIntegerField()
    column = models.CharField(max_length=1)
    is_transfer_point = models.BooleanField(default=False)
    pallet = models.OneToOneField(
        Pallet,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="storage_location"
    )

class Shuttle(models.Model):
    shuttle_number = models.CharField(max_length=50, unique=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ("IDLE", "Idle"),
            ("BUSY", "Busy"),
            ("MAINTENANCE", "Maintenance"),
        ],
        default="IDLE"
    )
    battery_level = models.PositiveIntegerField(default=100)


class OccupancyHistory(models.Model):
    snapshot_date = models.DateField(unique=True)
    occupied_locations = models.PositiveIntegerField()
    free_locations = models.PositiveIntegerField()

    def __str__(self):
        return str(self.snapshot_date)

