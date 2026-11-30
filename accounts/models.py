from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class WarehouseUser(AbstractUser):
    
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        AUDITOR = "AUDITOR", "Auditor"
        TECHNICIAN = "TECHNICIAN", "Technician"
    
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.TECHNICIAN
    )
    