import requests

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from accounts.models import FarmerProfile
from accounts.utils import profile_completion_redirect
from soil.models import SoilTest
from .models import CropRecommendationRequest, WeatherRecord
from .forms import CropRecommendationForm
from .services import get_crop_prediction
from .weather_service import get_weather_by_city
from recommendations.models import CropRecommendationRequest

def recommendation_home(request):
    return render(
        request,
        'recommendations/home.html'
    )


@login_required
def crop_recommendation(request):

    try:
        profile = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return profile_completion_redirect(request)

    form = (
        CropRecommendationForm(request.POST)
        if request.method == 'POST'
        else CropRecommendationForm()
    )

    # Show only the logged-in farmer's soil tests.
    form.fields['soil_test'].queryset = SoilTest.objects.filter(
        farmer=profile
    )
    has_soil_tests = form.fields['soil_test'].queryset.exists()

    if request.method == 'POST':

        if form.is_valid():

            recommendation = form.save(commit=False)
            recommendation.farmer = profile
            recommendation.recommended_crop = get_crop_prediction(
                recommendation.soil_test,
                {
                    'temperature': form.cleaned_data['temperature'],
                    'humidity': form.cleaned_data['humidity'],
                    'rainfall': form.cleaned_data['rainfall'],
                },
            )
            recommendation.save()
            return redirect('crop_recommendation')

    requests = CropRecommendationRequest.objects.filter(
        farmer=profile
    ).order_by('-created_at')

    return render(
        request,
        'recommendations/crop_recommendations.html',
        {
            'form': form,
            'requests': requests,
            'profile': profile,
            'has_soil_tests': has_soil_tests,
        }
    )

@login_required
def weather_dashboard(request):

    weather = None
    error = None
    city = request.GET.get("city", "").strip()

    if city:
        try:
            profile = FarmerProfile.objects.get(user=request.user)

            weather = get_weather_by_city(city)

            WeatherRecord.objects.create(
                farmer=profile,
                city=weather["city"],
                district=weather["district"],
                state=weather["state"],
                country=weather["country"],
                latitude=weather["latitude"],
                longitude=weather["longitude"],
                temperature=weather["temperature"],
                humidity=weather["humidity"],
                rainfall_today=weather["rainfall_today"],
                weather_time=weather["weather_time"],
            )

        except FarmerProfile.DoesNotExist:
            error = "Farmer profile not found."

        except ValueError as e:
            error = str(e)

        except requests.RequestException:
            error = "Weather service is temporarily unavailable."

        except (KeyError, IndexError, TypeError):
            error = "Weather information could not be processed."

    records = []

    if request.user.is_authenticated:
        try:
            profile = FarmerProfile.objects.get(user=request.user)
            records = WeatherRecord.objects.filter(
                farmer=profile
            ).order_by("-created_at")[:10]
        except FarmerProfile.DoesNotExist:
            pass

    return render(
        request,
        "recommendations/weather.html",
        {
            "weather": weather,
            "error": error,
            "city": city,
            "records": records,
        }
    )


@login_required
def recommendation_history(request):

    # Get the logged-in farmer's profile
    try:
        farmer = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return redirect("home")

    # Get this farmer's previous recommendations
    recommendations = (
        CropRecommendationRequest.objects
        .filter(farmer=farmer)
        .select_related("soil_test")
        .order_by("-created_at")
    )

    # Count recommendations
    total_recommendations = recommendations.count()

    # Get latest recommendation
    latest_recommendation = recommendations.first()

    context = {
        "recommendations": recommendations,
        "total_recommendations": total_recommendations,
        "latest_recommendation": latest_recommendation,
    }

    return render(
        request,
        "recommendations/recommendation_history.html",
        context
    )
