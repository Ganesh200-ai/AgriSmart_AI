from django.contrib import admin
from .models import FertilizerGuidance


@admin.register(FertilizerGuidance)
class FertilizerGuidanceAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "farmer",
        "soil_test",
        "created_at",
    )

    list_filter = ("created_at",)

    search_fields = (
        "farmer__full_name",
        "guidance_text",
    )