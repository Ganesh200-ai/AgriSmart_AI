from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.weather_alert_dashboard,
        name="weather_alert_dashboard"
    ),
]