from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from accounts.models import FarmerProfile
from .models import CropPlan, CropActivity
from .forms import CropPlanForm, CropActivityForm


@login_required
def crop_calendar_dashboard(request):

    try:
        farmer = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return redirect("home")

    crop_plans = (
        CropPlan.objects
        .filter(farmer=farmer)
        .prefetch_related("activities")
        .order_by("-sowing_date")
    )

    context = {
        "crop_plans": crop_plans,
    }

    return render(
        request,
        "crop_calendar/dashboard.html",
        context
    )


@login_required
def create_crop_plan(request):

    try:
        farmer = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return redirect("home")

    if request.method == "POST":

        form = CropPlanForm(request.POST)

        if form.is_valid():

            crop_plan = form.save(commit=False)
            crop_plan.farmer = farmer
            crop_plan.save()

            return redirect("crop_calendar_dashboard")

    else:
        form = CropPlanForm()

    return render(
        request,
        "crop_calendar/create_plan.html",
        {"form": form}
    )


@login_required
def add_crop_activity(request, plan_id):

    try:
        farmer = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return redirect("home")

    crop_plan = get_object_or_404(
        CropPlan,
        id=plan_id,
        farmer=farmer
    )

    if request.method == "POST":

        form = CropActivityForm(request.POST)

        if form.is_valid():

            activity = form.save(commit=False)
            activity.crop_plan = crop_plan
            activity.save()

            return redirect("crop_calendar_dashboard")

    else:
        form = CropActivityForm()

    return render(
        request,
        "crop_calendar/add_activity.html",
        {
            "form": form,
            "crop_plan": crop_plan,
        }
    )


@login_required
def update_activity_status(request, activity_id):

    try:
        farmer = FarmerProfile.objects.get(user=request.user)
    except FarmerProfile.DoesNotExist:
        return redirect("home")

    activity = get_object_or_404(
        CropActivity,
        id=activity_id,
        crop_plan__farmer=farmer
    )

    if request.method == "POST":

        new_status = request.POST.get("status")

        allowed_statuses = [
            "pending",
            "completed",
            "skipped",
        ]

        if new_status in allowed_statuses:
            activity.status = new_status
            activity.save(update_fields=["status"])

    return redirect("crop_calendar_dashboard")