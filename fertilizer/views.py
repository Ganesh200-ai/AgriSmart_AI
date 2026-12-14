from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from accounts.models import FarmerProfile
from .models import FertilizerGuidance
from .forms import FertilizerGuidanceForm


@login_required
def fertilizer_dashboard(request):

    try:
        farmer = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return redirect("home")

    guidance_records = (
        FertilizerGuidance.objects
        .filter(farmer=farmer)
        .select_related("soil_test")
        .order_by("-created_at")
    )

    if request.method == "POST":

        form = FertilizerGuidanceForm(
            request.POST,
            farmer=farmer
        )

        if form.is_valid():

            soil_test = form.cleaned_data["soil_test"]

            guidance_text = (
                "PRELIMINARY SOIL NUTRIENT INFORMATION\n\n"
                f"Nitrogen (N): {soil_test.nitrogen}\n"
                f"Phosphorus (P): {soil_test.phosphorus}\n"
                f"Potassium (K): {soil_test.potassium}\n\n"
                "Nutrient information:\n"
                "- Nitrogen supports leafy and vegetative growth.\n"
                "- Phosphorus supports root development and plant energy transfer.\n"
                "- Potassium supports water regulation and general plant functions.\n\n"
                "Important: These values are copied from your selected soil test. "
                "This page does not determine whether a nutrient is deficient "
                "or calculate fertilizer quantities. Check the crop-specific "
                "recommendation on your Soil Health Card and consult your "
                "local agriculture officer or qualified agronomist before "
                "applying fertilizer."
            )

            FertilizerGuidance.objects.create(
                farmer=farmer,
                soil_test=soil_test,
                guidance_text=guidance_text
            )

            return redirect("fertilizer_dashboard")

    else:
        form = FertilizerGuidanceForm(farmer=farmer)

    context = {
        "form": form,
        "guidance_records": guidance_records,
    }

    return render(
        request,
        "fertilizer/fertilizer_dashboard.html",
        context
    )