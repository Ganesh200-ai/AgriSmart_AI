
from django.db import models
from accounts.models import FarmerProfile
from soil.models import SoilTest


class CropRecommendationRequest(models.Model):

    IRRIGATION_CHOICES = [
        ('rainfed', 'Rainfed'),
        ('drip', 'Drip Irrigation'),
        ('sprinkler', 'Sprinkler Irrigation'),
        ('canal', 'Canal Irrigation'),
    ]

    SEASON_CHOICES = [
        ('kharif', 'Kharif'),
        ('rabi', 'Rabi'),
        ('zaid', 'Zaid'),
    ]

    farmer = models.ForeignKey(
        FarmerProfile,
        on_delete=models.CASCADE
    )

    soil_test = models.ForeignKey(
        SoilTest,
        on_delete=models.CASCADE
    )

    irrigation = models.CharField(
        max_length=20,
        choices=IRRIGATION_CHOICES,
        default='rainfed'
    )

    land_area = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    temperature = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True
    )

    humidity = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True
    )

    rainfall = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True
    )

    previous_crop = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    season = models.CharField(
        max_length=20,
        choices=SEASON_CHOICES
    )

    recommended_crop = models.CharField(
        max_length=100,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.recommended_crop or f"Recommendation #{self.pk}"

class WeatherRecord(models.Model):

    farmer = models.ForeignKey(
        FarmerProfile,
        on_delete=models.CASCADE,
        related_name="weather_records"
    )

    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)

    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=5
    )

    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=5
    )

    temperature = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    humidity = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    rainfall_today = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    weather_time = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city} - {self.farmer.full_name}"
