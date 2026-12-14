from django.contrib import admin
from .models import YieldPredictionRecord


@admin.register(YieldPredictionRecord)
class YieldPredictionRecordAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "farmer",
        "crop_plan",
        "predicted_total_yield_tons",
        "created_at",
    )

    list_filter = ("created_at",)

    search_fields = (
        "farmer__full_name",
        "crop_plan__crop_name",
    )