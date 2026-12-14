
from django import forms
from .models import CropRecommendationRequest


class CropRecommendationForm(forms.ModelForm):

    class Meta:
        model = CropRecommendationRequest

        fields = [
            'soil_test',
            'irrigation',
            'land_area',
            'temperature',
            'humidity',
            'rainfall',
            'previous_crop',
            'season',
        ]

        widgets = {
            'soil_test': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'irrigation': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'land_area': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter land area in acres',
                    'step': '0.01',
                    'min': '0.01'
                }
            ),

            'temperature': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                }
            ),

            'humidity': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'min': '0',
                    'max': '100',
                }
            ),

            'rainfall': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'min': '0',
                }
            ),

            'previous_crop': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter previous crop'
                }
            ),

            'season': forms.Select(
                attrs={'class': 'form-select'}
            ),
        }

    def clean_humidity(self):
        humidity = self.cleaned_data['humidity']
        if not 0 <= humidity <= 100:
            raise forms.ValidationError(
                'Humidity must be between 0 and 100.'
            )
        return humidity

    def clean_rainfall(self):
        rainfall = self.cleaned_data['rainfall']
        if rainfall < 0:
            raise forms.ValidationError(
                'Rainfall cannot be negative.'
            )
        return rainfall
