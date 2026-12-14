from django.db import models
from accounts.models import FarmerProfile
from soil.models import SoilTest
from crop_calendar.models import CropPlan


class YieldPredictionRecord(models.Model):

    farmer = models.ForeignKey(
        FarmerProfile,
        on_delete=models.CASCADE
    )

    crop_plan = models.ForeignKey(
        CropPlan,
        on_delete=models.CASCADE
    )

    soil_test = models.ForeignKey(
        SoilTest,
        on_delete=models.CASCADE
    )

    rainfall_mm = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    temperature_c = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    predicted_yield_per_hectare = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    predicted_total_yield_tons = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Yield Prediction - {self.crop_plan.crop_name}"