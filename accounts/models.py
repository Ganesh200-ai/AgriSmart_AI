
from django.db import models
from django.conf import settings


class FarmerProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(max_length=100)

    mobile = models.CharField(max_length=15)

    village = models.CharField(max_length=100)

    district = models.CharField(max_length=100)

    state = models.CharField(max_length=100, default="Maharashtra")

    land_area = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
