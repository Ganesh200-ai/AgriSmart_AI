from django.contrib import admin
from .models import WeatherAlert


@admin.register(WeatherAlert)
class WeatherAlertAdmin(admin.ModelAdmin):

    list_display = (
        "farmer",
        "weather_record",
        "alert_type",
        "severity",
        "created_at",
    )

    list_filter = (
        "alert_type",
        "severity",
        "created_at",
    )

    search_fields = (
        "farmer__full_name",
        "message",
    )