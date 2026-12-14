from django.urls import path
from . import views

urlpatterns = [
    path(
        '',
        views.soil_dashboard,
        name='soil_dashboard'
    ),
]
