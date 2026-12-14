
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from accounts.models import FarmerProfile
from recommendations.models import WeatherRecord

from weather_alerts.models import WeatherAlert
from weather_alerts.weather_service import analyze_weather


@login_required
def weather_alert_dashboard(request):

    try:
        farmer = FarmerProfile.objects.get(
            user=request.user
        )

    except FarmerProfile.DoesNotExist:
        return redirect("home")

    latest_weather = (
        WeatherRecord.objects
        .filter(farmer=farmer)
        .order_by("-created_at")
        .first()
    )

    if request.method == "POST" and latest_weather:

        generated_alerts = analyze_weather(latest_weather)

        for alert in generated_alerts:

            WeatherAlert.objects.update_or_create(
                weather_record=latest_weather,
                alert_type=alert["alert_type"],
                defaults={
                    "farmer": farmer,
                    "severity": alert["severity"],
                    "message": alert["message"],
                }
            )

        return redirect("weather_alert_dashboard")

    alerts = WeatherAlert.objects.filter(
        farmer=farmer
    ).select_related(
        "weather_record"
    ).order_by("-created_at")

    context = {
        "latest_weather": latest_weather,
        "alerts": alerts,
        "total_alerts": alerts.count(),
    }

    return render(
        request,
        "weather_alerts/dashboard.html",
        context
    )
