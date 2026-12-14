from django.contrib import admin
from .models import CropPlan, CropActivity


class CropActivityInline(admin.TabularInline):
    model = CropActivity
    extra = 0


@admin.register(CropPlan)
class CropPlanAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "farmer",
        "crop_name",
        "season",
        "sowing_date",
    )

    list_filter = ("season",)

    search_fields = (
        "farmer__full_name",
        "crop_name",
    )

    inlines = [CropActivityInline]


@admin.register(CropActivity)
class CropActivityAdmin(admin.ModelAdmin):

    list_display = (
        "activity_name",
        "crop_plan",
        "scheduled_date",
        "status",
    )

    list_filter = ("status", "scheduled_date")