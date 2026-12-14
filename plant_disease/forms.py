from django import forms
from .models import PlantDiseaseRecord


class PlantDiseaseForm(forms.ModelForm):

    class Meta:
        model = PlantDiseaseRecord

        fields = [
            'crop_name',
            'leaf_image',
        ]

        widgets = {
            'crop_name': forms.TextInput(
                attrs={
                    'placeholder': 'Example: Soybean'
                }
            ),
        }

    def clean_leaf_image(self):

        image = self.cleaned_data.get('leaf_image')

        if image:

            allowed_types = [
                'image/jpeg',
                'image/png',
                'image/webp',
            ]

            if image.content_type not in allowed_types:
                raise forms.ValidationError(
                    'Upload only JPG, PNG or WEBP images.'
                )

            if image.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    'Image size must be less than 5 MB.'
                )

        return image