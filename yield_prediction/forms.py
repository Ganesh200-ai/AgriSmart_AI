from django import forms

from crop_calendar.models import CropPlan
from soil.models import SoilTest


class YieldPredictionForm(forms.Form):

    crop_plan = forms.ModelChoiceField(
        queryset=CropPlan.objects.none(),
        label="Select Crop Plan"
    )

    soil_test = forms.ModelChoiceField(
        queryset=SoilTest.objects.none(),
        label="Select Soil Test"
    )

    rainfall_mm = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0,
        label="Rainfall (mm)"
    )

    temperature_c = forms.DecimalField(
        max_digits=6,
        decimal_places=2,
        min_value=-50,
        max_value=60,
        label="Temperature (°C)"
    )

    def __init__(self, *args, farmer=None, **kwargs):

        super().__init__(*args, **kwargs)

        if farmer:

            self.fields["crop_plan"].queryset = (
                CropPlan.objects.filter(farmer=farmer)
            )

            self.fields["soil_test"].queryset = (
                SoilTest.objects.filter(farmer=farmer)
            )