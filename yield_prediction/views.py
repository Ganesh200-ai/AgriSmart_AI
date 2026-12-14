from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from accounts.models import FarmerProfile

from .models import YieldPredictionRecord
from .forms import YieldPredictionForm
from .prediction_service import predict_yield


@login_required
def yield_prediction_dashboard(request):

    try:
        farmer = FarmerProfile.objects.get(user=request.user)

    except FarmerProfile.DoesNotExist:
        return redirect("home")

    prediction_records = (
        YieldPredictionRecord.objects
        .filter(farmer=farmer)
        .select_related("crop_plan", "soil_test")
        .order_by("-created_at")
    )

    result = None

    if request.method == "POST":

        form = YieldPredictionForm(
            request.POST,
            farmer=farmer
        )

        if form.is_valid():

            crop_plan = form.cleaned_data["crop_plan"]

            soil_test = form.cleaned_data["soil_test"]

            rainfall = form.cleaned_data["rainfall_mm"]

            temperature = form.cleaned_data["temperature_c"]

            predicted_per_hectare = predict_yield(
                crop_type=crop_plan.crop_name,
                season=crop_plan.get_season_display(),
                nitrogen=float(soil_test.nitrogen),
                phosphorus=float(soil_test.phosphorus),
                potassium=float(soil_test.potassium),
                rainfall_mm=float(rainfall),
                temperature_c=float(temperature),
            )

            # Lesson 18 crop plan area is displayed in acres.
            area_hectares = (
                Decimal(str(crop_plan.land_area))
                * Decimal("0.404686")
            )

            total_yield = (
                Decimal(str(predicted_per_hectare))
                * area_hectares
            )

            record = YieldPredictionRecord.objects.create(
                farmer=farmer,
                crop_plan=crop_plan,
                soil_test=soil_test,
                rainfall_mm=rainfall,
                temperature_c=temperature,
                predicted_yield_per_hectare=Decimal(
                    str(round(predicted_per_hectare, 2))
                ),
                predicted_total_yield_tons=total_yield.quantize(
                    Decimal("0.01")
                ),
            )

            result = record

            form = YieldPredictionForm(farmer=farmer)

    else:

        form = YieldPredictionForm(farmer=farmer)

    context = {
        "form": form,
        "result": result,
        "prediction_records": prediction_records,
    }

    return render(
        request,
        "yield_prediction/dashboard.html",
        context
    )