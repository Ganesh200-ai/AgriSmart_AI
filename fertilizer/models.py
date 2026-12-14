from django.db import models
from accounts.models import FarmerProfile
from soil.models import SoilTest


class FertilizerGuidance(models.Model):

    farmer = models.ForeignKey(
        FarmerProfile,
        on_delete=models.CASCADE
    )

    soil_test = models.ForeignKey(
        SoilTest,
        on_delete=models.CASCADE
    )

    guidance_text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Fertilizer Guidance - {self.farmer.full_name}"