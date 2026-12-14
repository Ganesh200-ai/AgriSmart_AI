
from django.db import models
from accounts.models import FarmerProfile
from recommendations.models import WeatherRecord


class WeatherAlert(models.Model):

    ALERT_CHOICES = [
        ("heavy_rain", "Heavy Rainfall Warning"),
        ("high_temperature", "High Temperature Warning"),
        ("low_rainfall", "Low Rainfall Observation"),
        ("hot_dry", "Hot and Dry Weather Warning"),
    ]

    SEVERITY_CHOICES = [
        ("info", "Information"),
        ("warning", "Warning"),
        ("high", "High Risk"),
    ]

    farmer = models.ForeignKey(
        FarmerProfile,
        on_delete=models.CASCADE
    )

    weather_record = models.ForeignKey(
        WeatherRecord,
        on_delete=models.CASCADE,
        related_name="risk_alerts"
    )

    alert_type = models.CharField(
        max_length=30,
        choices=ALERT_CHOICES
    )

    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES
    )

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["weather_record", "alert_type"],
                name="unique_weather_alert_per_record"
            )
        ]

    def __str__(self):
        return f"{self.farmer.full_name} - {self.get_alert_type_display()}"
