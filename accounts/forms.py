
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import FarmerProfile


class FarmerRegistrationForm(UserCreationForm):

    full_name = forms.CharField(max_length=100)

    mobile = forms.CharField(max_length=15)

    village = forms.CharField(max_length=100)

    district = forms.CharField(max_length=100)

    state = forms.CharField(
        max_length=100,
        initial="Maharashtra"
    )

    land_area = forms.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    class Meta:
        model = User
        fields = [
            'username',
            'password1',
            'password2'
        ]


class FarmerProfileForm(forms.ModelForm):

    class Meta:
        model = FarmerProfile
        fields = [
            'full_name',
            'mobile',
            'village',
            'district',
            'state',
            'land_area',
        ]
