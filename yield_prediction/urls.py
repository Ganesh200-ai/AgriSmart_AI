from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.yield_prediction_dashboard,
        name="yield_prediction_dashboard"
    ),
]