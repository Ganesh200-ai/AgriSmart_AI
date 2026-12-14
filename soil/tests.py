from types import SimpleNamespace
from unittest.mock import patch

from django.test import RequestFactory, SimpleTestCase

from soil import views


class MissingFarmerProfileTests(SimpleTestCase):
    def test_soil_dashboard_redirects_to_profile_completion(self):
        request = RequestFactory().get('/soil/', HTTP_HOST='localhost')
        request.user = SimpleNamespace(is_authenticated=True)

        with patch.object(
            views.FarmerProfile.objects,
            'get',
            side_effect=views.FarmerProfile.DoesNotExist,
        ):
            response = views.soil_dashboard(request)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.url,
            '/accounts/profile/complete/?next=%2Fsoil%2F',
        )
