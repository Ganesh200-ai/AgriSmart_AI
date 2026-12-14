
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from accounts.models import FarmerProfile
from accounts.utils import profile_completion_redirect
from .models import SoilTest
from .forms import SoilTestForm


@login_required
def soil_dashboard(request):

    try:
        profile = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return profile_completion_redirect(request)

    if request.method == 'POST':
        form = SoilTestForm(request.POST)

        if form.is_valid():
            soil_test = form.save(commit=False)
            soil_test.farmer = profile
            soil_test.save()

            return redirect('soil_dashboard')

    else:
        form = SoilTestForm()

    soil_records = SoilTest.objects.filter(
        farmer=profile
    ).order_by('-test_date')

    return render(
        request,
        'soil/soil_dashboard.html',
        {
            'form': form,
            'soil_records': soil_records,
            'profile': profile,
        }
    )
