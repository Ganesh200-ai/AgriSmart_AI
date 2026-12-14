
from django.db import models
from accounts.models import FarmerProfile


class SoilTest(models.Model):

    farmer = models.ForeignKey(
        FarmerProfile,
        on_delete=models.CASCADE,
        related_name='soil_tests'
    )

    nitrogen = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    phosphorus = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    potassium = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    ph_value = models.DecimalField(
        max_digits=4,
        decimal_places=2
    )

    organic_carbon = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    test_date = models.DateField()

    report_reference = models.CharField(
        max_length=100,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Soil Test - {self.farmer.full_name}"
