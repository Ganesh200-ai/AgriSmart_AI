from django.urls import path
from . import views

urlpatterns = [
    path(
        '',
        views.disease_detection_dashboard,
        name='disease_detection_dashboard'
    ),
]