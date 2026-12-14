from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.crop_recommendation,
        name='crop_recommendation'
    ),

    path(
        'weather/',
        views.weather_dashboard,
        name='weather_dashboard'
    ),
    path(
        "history/",
        views.recommendation_history,
        name="recommendation_history"
),
]