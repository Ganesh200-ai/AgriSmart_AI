from urllib.parse import urlencode

from django.shortcuts import redirect
from django.urls import reverse


def profile_completion_redirect(request):
    query = urlencode({'next': request.get_full_path()})
    return redirect(f"{reverse('complete_profile')}?{query}")
