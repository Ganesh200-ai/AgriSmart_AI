
from django.contrib import admin
from .models import WeatherRecord


@admin.register(WeatherRecord)
class WeatherRecordAdmin(admin.ModelAdmin):

    list_display = (
        "farmer",
        "city",
        "temperature",
        "humidity",
        "rainfall_today",
        "created_at",
    )

    search_fields = (
        "city",
        "farmer__full_name",
    )

    list_filter = (
        "state",
        "created_at",
    )

    ordering = ("-created_at",)
