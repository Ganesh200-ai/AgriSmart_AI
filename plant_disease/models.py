from django.db import models
from accounts.models import FarmerProfile


class PlantDiseaseRecord(models.Model):

    STATUS_CHOICES = [
    ('pending', 'Pending AI Analysis'),
    ('analyzed', 'AI Analysis Completed'),
    ('reviewed', 'Expert Reviewed'),
    ]

    farmer = models.ForeignKey(
        FarmerProfile,
        on_delete=models.CASCADE
    )

    crop_name = models.CharField(max_length=100)

    leaf_image = models.ImageField(
        upload_to='crop_disease_images/'
    )

    predicted_disease = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    confidence_score = models.FloatField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.crop_name} - {self.farmer.full_name}"