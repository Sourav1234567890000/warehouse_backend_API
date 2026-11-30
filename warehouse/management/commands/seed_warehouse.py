from django.core.management.base import BaseCommand
from warehouse.models import StorageLocation, Shuttle

class Command(BaseCommand):

    help = "Initialize warehouse locations and shuttle"
    def handle(self, *args, **options):
        self.stdout.write("Initializing warehouse...")
        columns = ["A", "B", "C", "D", "E"]

        for row in range(1, 6):
            for column in columns:
                location_code = f"{column}{row}"

                StorageLocation.objects.get_or_create(
                    location_code=location_code,
                    defaults={
                        "row": row,
                        "column": column,
                        "is_transfer_point": location_code == "A1"
                    }   
                )
                
                Shuttle.objects.get_or_create(
                    shuttle_number="SHUTTLE-01",
                    defaults={
                        "status" : "IDLE",
                        "battery_level" : 100
                    }
                )