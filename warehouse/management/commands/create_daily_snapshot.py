from django.core.management.base import BaseCommand
from warehouse.services import create_daily_occupancy_snapshot


class Command(BaseCommand):

    help = "Create or update the daily warehouse occupancy snapshot"

    def handle(self, *args, **options):

        # Create today's occupancy snapshot
        snapshot = create_daily_occupancy_snapshot()

        self.stdout.write(
            self.style.SUCCESS(
                f"Occupancy snapshot saved for {snapshot.snapshot_date}"
            )
        )