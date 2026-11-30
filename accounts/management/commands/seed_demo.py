from dotenv import load_dotenv
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import os 
from django.core.management.base import CommandError
from django.db import transaction

class Command(BaseCommand):
    help = "Seed demo users"
    
    def handle(self, *args, **options):
        load_dotenv()
        User = get_user_model()
        
        demo_users = [
            {
                "username": os.environ.get("EVAL_ADMIN_USERNAME"),
                "password": os.environ.get("EVAL_ADMIN_PASSWORD"),
                "role": User.Role.ADMIN,
            },
            {
                "username": os.environ.get("EVAL_AUDITOR_USERNAME"),
                "password": os.environ.get("EVAL_AUDITOR_PASSWORD"),
                "role": User.Role.AUDITOR,
            },
            {
                "username": os.environ.get("EVAL_TECHNICIAN_USERNAME"),
                "password": os.environ.get("EVAL_TECHNICIAN_PASSWORD"),
                "role": User.Role.TECHNICIAN,
            },
        ]
        
        for demo_user in demo_users:
            username = demo_user["username"]
            password = demo_user["password"]

            if not username or not password:
                raise CommandError(
                    "All EVAL_* username and password variables are required."
                )

            if not 12 <= len(password) <= 128:
                raise CommandError(
                    f"Invalid password length for {username}. "
                    "Passwords must be 12–128 characters."
                )

            if any(char.isspace() for char in password):
                raise CommandError(
                    f"Password for {username} must not contain whitespace."
                )

        usernames = [demo_user["username"] for demo_user in demo_users]

        if len(usernames) != len(set(usernames)):
            raise CommandError("Demo usernames must be unique.")
        
        with transaction.atomic():
            for demo_user in demo_users:
                user, created = User.objects.get_or_create(
                    username=demo_user["username"],
                    defaults={
                        "role": demo_user["role"],
                        "is_active": True,
                        "is_staff": False,
                        "is_superuser": False,
                    },
                )

                user.role = demo_user["role"]
                user.is_active = True
                user.is_staff = False
                user.is_superuser = False

                user.set_password(demo_user["password"])

                user.save()

                action = "Created" if created else "Updated"

                self.stdout.write(
                    self.style.SUCCESS(
                        f"{action} demo user: {user.username}"
                    )
                )

                self.stdout.write(
                self.style.SUCCESS("Demo user seeding completed.")
                )
        
        
        self.stdout.write("Seeding demo users...")