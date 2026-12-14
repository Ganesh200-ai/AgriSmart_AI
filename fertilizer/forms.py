from django import forms
from soil.models import SoilTest


class FertilizerGuidanceForm(forms.Form):

    soil_test = forms.ModelChoiceField(
        queryset=SoilTest.objects.none(),
        label="Select Soil Test Report",
        empty_label="Choose your soil test report"
    )

    def __init__(self, *args, farmer=None, **kwargs):
        super().__init__(*args, **kwargs)

        if farmer:
            self.fields["soil_test"].queryset = (
                SoilTest.objects.filter(farmer=farmer)
                .order_by("-test_date")
            )