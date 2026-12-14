from django import forms
from .models import SoilTest


class SoilTestForm(forms.ModelForm):

    class Meta:
        model = SoilTest

        fields = [
            'nitrogen',
            'phosphorus',
            'potassium',
            'ph_value',
            'organic_carbon',
            'test_date',
            'report_reference',
        ]

        widgets = {
            'test_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }