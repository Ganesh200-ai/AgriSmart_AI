
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import FarmerProfileForm, FarmerRegistrationForm
from .models import FarmerProfile
from .utils import profile_completion_redirect


def register(request):

    if request.method == 'POST':

        form = FarmerRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            FarmerProfile.objects.create(
                user=user,
                full_name=form.cleaned_data['full_name'],
                mobile=form.cleaned_data['mobile'],
                village=form.cleaned_data['village'],
                district=form.cleaned_data['district'],
                state=form.cleaned_data['state'],
                land_area=form.cleaned_data['land_area']
            )

            login(request, user)

            return redirect('farmer_dashboard')

    else:

        form = FarmerRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('farmer_dashboard')

    else:

        form = AuthenticationForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


@login_required
def farmer_dashboard(request):

    try:
        profile = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return profile_completion_redirect(request)

    return render(
        request,
        'accounts/dashboard.html',
        {'profile': profile}
    )


@login_required
def complete_profile(request):

    if FarmerProfile.objects.filter(user=request.user).exists():
        return redirect('farmer_dashboard')

    next_url = request.POST.get('next') or request.GET.get('next', '')

    if request.method == 'POST':
        form = FarmerProfileForm(request.POST)

        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()

            if url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)

            return redirect('farmer_dashboard')
    else:
        form = FarmerProfileForm()

    return render(
        request,
        'accounts/complete_profile.html',
        {
            'form': form,
            'next': next_url,
        }
    )


@login_required
def logout_view(request):

    if request.method == 'POST':

        logout(request)

        return redirect('home')

    return redirect('farmer_dashboard')
