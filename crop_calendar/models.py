from django.db import models
from accounts.models import FarmerProfile


class CropPlan(models.Model):

    SEASON_CHOICES = [
        ('kharif', 'Kharif'),
        ('rabi', 'Rabi'),
        ('zaid', 'Zaid'),
    ]

    farmer = models.ForeignKey(
        FarmerProfile,
        on_delete=models.CASCADE
    )

    crop_name = models.CharField(max_length=100)

    season = models.CharField(
        max_length=20,
        choices=SEASON_CHOICES
    )

    land_area = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    sowing_date = models.DateField()

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.crop_name} - {self.farmer.full_name}"


class CropActivity(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('skipped', 'Skipped'),
    ]

    crop_plan = models.ForeignKey(
        CropPlan,
        on_delete=models.CASCADE,
        related_name='activities'
    )

    activity_name = models.CharField(max_length=150)

    scheduled_date = models.DateField()

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.activity_name