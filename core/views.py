from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Avg, Count

from accounts.models import FarmerProfile
from soil.models import SoilTest

from recommendations.models import (
    CropRecommendationRequest,
    WeatherRecord,
)
from django.shortcuts import get_object_or_404
from django.db.models import Q

from recommendations.models import CropRecommendationRequest

from plant_disease.models import PlantDiseaseRecord
from weather_alerts.models import WeatherAlert

def home(request):
    return render(request, 'core/home.html')


@staff_member_required
def admin_dashboard(request):

    # ---------------------------------
    # 1. Dashboard total counts
    # ---------------------------------

    total_farmers = FarmerProfile.objects.count()

    total_soil_tests = SoilTest.objects.count()

    total_crop_requests = CropRecommendationRequest.objects.count()

    total_weather_records = WeatherRecord.objects.count()


    # ---------------------------------
    # 2. Recent farmer registrations
    # ---------------------------------

    recent_farmers = FarmerProfile.objects.order_by(
        "-created_at"
    )[:5]


    # ---------------------------------
    # 3. Recent crop requests
    # ---------------------------------

    recent_crop_requests = (
        CropRecommendationRequest.objects
        .select_related("farmer")
        .order_by("-created_at")[:5]
    )


    # ---------------------------------
    # 4. Farmers grouped by district
    # ---------------------------------

    farmers_by_district = list(
        FarmerProfile.objects
        .values("district")
        .annotate(total=Count("id"))
        .order_by("-total")
    )


    # ---------------------------------
    # 5. Crop requests grouped by recommended crop
    # ---------------------------------

    crop_status_data = list(
        CropRecommendationRequest.objects
        .exclude(recommended_crop__isnull=True)
        .exclude(recommended_crop="")
        .values("recommended_crop")
        .annotate(total=Count("id"))
        .order_by("-total")
)


    # ---------------------------------
    # 6. Soil tests grouped by month
    # ---------------------------------

    soil_monthly_data = list(
        SoilTest.objects
        .values("test_date__month")
        .annotate(total=Count("id"))
        .order_by("test_date__month")
    )


    # ---------------------------------
    # 7. Weather records grouped by city
    # ---------------------------------

    weather_by_city = list(
        WeatherRecord.objects
        .values("city")
        .annotate(total=Count("id"))
        .order_by("-total")[:7]
    )


    # ---------------------------------
    # 8. Send everything to HTML
    # ---------------------------------

    context = {

        "total_farmers": total_farmers,
        "total_soil_tests": total_soil_tests,
        "total_crop_requests": total_crop_requests,
        "total_weather_records": total_weather_records,

        "recent_farmers": recent_farmers,
        "recent_crop_requests": recent_crop_requests,

        "farmers_by_district": farmers_by_district,
        "crop_status_data": crop_status_data,
        "soil_monthly_data": soil_monthly_data,
        "weather_by_city": weather_by_city,

    }

    return render(
        request,
        "core/admin_dashboard.html",
        context
    )

@staff_member_required
def government_farmer_list(request):

    farmers = FarmerProfile.objects.all().order_by("-created_at")

    # Search farmer by name or mobile number
    search_query = request.GET.get("search", "")

    if search_query:
        farmers = farmers.filter(
            Q(full_name__icontains=search_query) |
            Q(mobile__icontains=search_query)
        )

    # Filter farmer by district
    selected_district = request.GET.get("district", "")

    if selected_district:
        farmers = farmers.filter(district=selected_district)

    # Get available districts
    districts = (
        FarmerProfile.objects
        .values_list("district", flat=True)
        .distinct()
        .order_by("district")
    )

    context = {
        "farmers": farmers,
        "search_query": search_query,
        "districts": districts,
        "selected_district": selected_district,
    }

    return render(
        request,
        "core/government_farmer_list.html",
        context
    )

@staff_member_required
def government_farmer_detail(request, farmer_id):

    farmer = get_object_or_404(
        FarmerProfile,
        id=farmer_id
    )

    # Get this farmer's soil test history
    soil_history = SoilTest.objects.filter(
        farmer=farmer
    ).order_by("-test_date")

    # Get this farmer's crop recommendation history
    crop_history = (
        CropRecommendationRequest.objects
        .filter(farmer=farmer)
        .select_related("soil_test")
        .order_by("-created_at")
    )

    context = {
        "farmer": farmer,
        "soil_history": soil_history,
        "crop_history": crop_history,
    }

    return render(
        request,
        "core/government_farmer_detail.html",
        context
    )



@staff_member_required
def government_crop_monitoring(request):

    # 1. Get crop recommendation records
    crop_requests = (
        CropRecommendationRequest.objects
        .select_related("farmer", "soil_test")
        .exclude(recommended_crop__isnull=True)
        .exclude(recommended_crop="")
        .order_by("-created_at")
    )

    # 2. Filter by district
    selected_district = request.GET.get("district", "")

    if selected_district:
        crop_requests = crop_requests.filter(
            farmer__district=selected_district
        )

    # 3. Filter by season
    selected_season = request.GET.get("season", "")

    if selected_season:
        crop_requests = crop_requests.filter(
            season=selected_season
        )

    # 4. Crop-wise statistics
    crop_statistics = (
        crop_requests
        .values("recommended_crop")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    # 5. District-wise statistics
    district_statistics = (
        crop_requests
        .values("farmer__district")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    # 6. Season-wise statistics
    season_statistics = (
        crop_requests
        .values("season")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    # 7. Available districts
    districts = (
        FarmerProfile.objects
        .values_list("district", flat=True)
        .distinct()
        .order_by("district")
    )

    # 8. Dashboard totals
    total_requests = crop_requests.count()

    total_crops = crop_statistics.count()

    context = {
        "crop_requests": crop_requests,
        "crop_statistics": crop_statistics,
        "district_statistics": district_statistics,
        "season_statistics": season_statistics,
        "districts": districts,
        "selected_district": selected_district,
        "selected_season": selected_season,
        "total_requests": total_requests,
        "total_crops": total_crops,
    }

    return render(
        request,
        "core/government_crop_monitoring.html",
        context
    )


@staff_member_required
def government_disease_monitoring(request):

    all_disease_records = PlantDiseaseRecord.objects.select_related("farmer")

    districts = (
        all_disease_records
        .order_by()
        .values_list("farmer__district", flat=True)
        .distinct()
        .order_by("farmer__district")
    )

    selected_district = request.GET.get("district", "")
    disease_records = all_disease_records

    if selected_district:
        disease_records = disease_records.filter(
            farmer__district=selected_district
        )

    total_detections = disease_records.count()
    completed_detections = disease_records.filter(
        status__in=("analyzed", "reviewed")
    ).count()
    pending_detections = disease_records.filter(status="pending").count()

    average_confidence = (
        disease_records.aggregate(average=Avg("confidence_score"))["average"]
        or 0
    )

    disease_statistics = (
        disease_records
        .exclude(predicted_disease__isnull=True)
        .exclude(predicted_disease="")
        .values("predicted_disease")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    district_statistics = (
        disease_records
        .values("farmer__district")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    recent_records = disease_records.order_by("-created_at")[:10]

    context = {
        "total_detections": total_detections,
        "completed_detections": completed_detections,
        "pending_detections": pending_detections,
        "average_confidence": average_confidence,
        "disease_statistics": disease_statistics,
        "district_statistics": district_statistics,
        "districts": districts,
        "selected_district": selected_district,
        "recent_records": recent_records,
    }

    return render(
        request,
        "core/government_disease_monitoring.html",
        context
    )


@staff_member_required
def government_analytics(request):
    disease_records = PlantDiseaseRecord.objects.select_related("farmer")

    total_disease_records = disease_records.count()
    analyzed_disease_records = disease_records.filter(
        status="analyzed"
    ).count()
    pending_disease_records = disease_records.filter(
        status="pending"
    ).count()
    average_confidence = disease_records.filter(
        confidence_score__isnull=False
    ).aggregate(
        average=Avg("confidence_score")
    )["average"]

    disease_stats = list(
        disease_records
        .exclude(predicted_disease__isnull=True)
        .exclude(predicted_disease="")
        .values("predicted_disease")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    weather_records = WeatherAlert.objects.select_related(
        "farmer",
        "weather_record"
    )
    total_weather_alerts = weather_records.count()
    high_risk_alerts = weather_records.filter(severity="high").count()
    warning_alerts = weather_records.filter(severity="warning").count()
    information_alerts = weather_records.filter(severity="info").count()

    weather_stats = list(
        weather_records
        .values("alert_type")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    disease_district_stats = list(
        disease_records
        .values("farmer__district")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    weather_district_stats = list(
        weather_records
        .values("farmer__district")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    recent_weather_alerts = weather_records[:10]
    recent_disease_records = disease_records.order_by("-created_at")[:10]

    context = {
        "total_disease_records": total_disease_records,
        "analyzed_disease_records": analyzed_disease_records,
        "pending_disease_records": pending_disease_records,
        "average_confidence": average_confidence,
        "disease_stats": disease_stats,
        "total_weather_alerts": total_weather_alerts,
        "high_risk_alerts": high_risk_alerts,
        "warning_alerts": warning_alerts,
        "information_alerts": information_alerts,
        "weather_stats": weather_stats,
        "disease_district_stats": disease_district_stats,
        "weather_district_stats": weather_district_stats,
        "recent_weather_alerts": recent_weather_alerts,
        "recent_disease_records": recent_disease_records,
    }

    return render(
        request,
        "core/government_analytics.html",
        context
    )

