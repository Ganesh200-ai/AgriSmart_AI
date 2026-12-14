from django import forms
from .models import CropPlan, CropActivity


class CropPlanForm(forms.ModelForm):

    class Meta:
        model = CropPlan

        fields = [
            'crop_name',
            'season',
            'land_area',
            'sowing_date',
            'notes',
        ]

        widgets = {
            'sowing_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'notes': forms.Textarea(
                attrs={
                    'rows': 3,
                    'placeholder': 'Enter additional farming notes'
                }
            ),
        }


class CropActivityForm(forms.ModelForm):

    class Meta:
        model = CropActivity

        fields = [
            'activity_name',
            'scheduled_date',
            'description',
        ]

        widgets = {
            'scheduled_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'description': forms.Textarea(
                attrs={
                    'rows': 3,
                    'placeholder': 'Enter activity details'
                }
            ),
        }