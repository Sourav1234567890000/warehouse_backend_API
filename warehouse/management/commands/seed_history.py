from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from warehouse.models import OccupancyHistory
from warehouse.services import create_daily_occupancy_snapshot


class Command(BaseCommand):
    help = "Create sample history for the past six days, plus today"

    def handle(self, *args, **options):
        today = timezone.localdate()
        # Synthetic values; existing days are never overwritten
        for days_ago, occupied in zip(range(6, 0, -1), [4, 6, 5, 8, 7, 9]):
            OccupancyHistory.objects.get_or_create(
                snapshot_date=today - timedelta(days=days_ago),
                defaults={"occupied_locations": occupied, "free_locations": 24 - occupied},
            )
        create_daily_occupancy_snapshot()  # today = real current state