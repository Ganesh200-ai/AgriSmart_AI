from django.contrib import admin
from .models import PlantDiseaseRecord


@admin.register(PlantDiseaseRecord)
class PlantDiseaseRecordAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'farmer',
        'crop_name',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'farmer__full_name',
        'crop_name',
    )