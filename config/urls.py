"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from django.contrib import admin
from django.urls import path, include
from core import views
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse


def health_check(request):
    return HttpResponse("ok")

urlpatterns = [
    path("health/", health_check, name="health_check"),
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),

    path(
        "government/dashboard/",
        views.admin_dashboard,
        name="admin_dashboard"
    ),

    path(
    "government/farmers/",
    views.government_farmer_list,
    name="government_farmer_list"
    ),

    path(
        "government/farmers/<int:farmer_id>/",
        views.government_farmer_detail,
        name="government_farmer_detail"
    ),

    path("fertilizer/", include("fertilizer.urls")),

    path("crop-calendar/", include("crop_calendar.urls")),

    path(
        "government/crop-monitoring/",
        views.government_crop_monitoring,
        name="government_crop_monitoring"
    ),

    path(
        "government/disease-monitoring/",
        views.government_disease_monitoring,
        name="government_disease_monitoring"
    ),

    path(
        "government/analytics/",
        views.government_analytics,
        name="government_analytics"
    ),

    path(
        "yield-prediction/",
        include("yield_prediction.urls")
    ),

    path(
    'disease-detection/',
    include('plant_disease.urls')
    ),

    path(
    "weather-alerts/",
    include("weather_alerts.urls")
    ),

    path("accounts/", include("accounts.urls")),
    path("soil/", include("soil.urls")),
    path("recommendations/", include("recommendations.urls")),
]
if settings.DEBUG:
    urlpatterns += static(
    settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )

    



