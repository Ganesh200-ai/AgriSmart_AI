import logging

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from accounts.models import FarmerProfile

from .models import PlantDiseaseRecord
from .forms import PlantDiseaseForm
from .ml_models.disease_prediction import predict_disease


logger = logging.getLogger(__name__)


@login_required
def disease_detection_dashboard(request):

    try:
        farmer = FarmerProfile.objects.get(user=request.user)

    except FarmerProfile.DoesNotExist:
        return redirect('home')

    if request.method == 'POST':

        form = PlantDiseaseForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            disease_record = form.save(commit=False)

            disease_record.farmer = farmer

            disease_record.save()

            try:
                result = predict_disease(disease_record.leaf_image.path)
            except FileNotFoundError:
                logger.exception("Disease model checkpoint is missing.")
                messages.error(
                    request,
                    "The AI model is not available. Your image was saved, "
                    "but no prediction was made."
                )
            except (OSError, RuntimeError, KeyError, ValueError):
                logger.exception(
                    "Disease analysis failed for record %s.",
                    disease_record.pk
                )
                messages.error(
                    request,
                    "AI analysis could not be completed. Your image was "
                    "saved and remains pending. Check the server logs."
                )
            else:
                disease_record.predicted_disease = result['disease']
                disease_record.confidence_score = result['confidence']
                disease_record.status = 'analyzed'
                disease_record.save(
                    update_fields=[
                        'predicted_disease',
                        'confidence_score',
                        'status',
                    ]
                )
                messages.success(
                    request,
                    f"AI analysis complete: {disease_record.predicted_disease} "
                    f"({disease_record.confidence_score}% confidence)."
                )

            return redirect('disease_detection_dashboard')

    else:

        form = PlantDiseaseForm()

    disease_records = (
        PlantDiseaseRecord.objects
        .filter(farmer=farmer)
        .order_by('-created_at')
    )

    context = {
        'form': form,
        'records': disease_records,
    }

    return render(
        request,
        'plant_disease/dashboard.html',
        context
    )
def disease_home(request):
    return render(request, 'plant_disease/home.html')