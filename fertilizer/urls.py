from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.fertilizer_dashboard,
        name="fertilizer_dashboard"
    ),
]