from types import SimpleNamespace
from unittest.mock import Mock, patch

from django.contrib.auth.models import AnonymousUser
from django.template.loader import get_template
from django.test import RequestFactory, SimpleTestCase

from core.views import home
from recommendations import views


class CropRecommendationViewTests(SimpleTestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.profile = SimpleNamespace(full_name='Test Farmer')

    def test_project_templates_are_discoverable(self):
        self.assertIsNotNone(get_template('core/home.html'))
        self.assertIsNotNone(
            get_template('recommendations/crop_recommendations.html')
        )

    def test_home_page_renders(self):
        request = self.factory.get('/')
        request.user = AnonymousUser()
        request._messages = []

        response = home(request)

        self.assertEqual(response.status_code, 200)

    def test_recommendation_home_renders(self):
        response = views.recommendation_home(self.factory.get('/recommendations/'))

        self.assertEqual(response.status_code, 200)

    def test_get_renders_page_with_soil_test_state(self):
        soil_queryset = Mock()
        soil_queryset.exists.return_value = False
        history_queryset = Mock()
        history_queryset.order_by.return_value = []
        form = SimpleNamespace(
            fields={'soil_test': SimpleNamespace(queryset=None)}
        )
        request = self.factory.get('/recommendations/')
        request.user = SimpleNamespace(is_authenticated=True)
        request._messages = []

        with (
            patch.object(views.FarmerProfile.objects, 'get', return_value=self.profile),
            patch.object(views.SoilTest.objects, 'filter', return_value=soil_queryset),
            patch.object(
                views.CropRecommendationRequest.objects,
                'filter',
                return_value=history_queryset,
            ),
            patch.object(views, 'CropRecommendationForm', return_value=form),
        ):
            response = views.crop_recommendation(request)

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'AI Crop Recommendation', response.content)
        self.assertIn(b'You have not added a soil report yet.', response.content)

    def test_post_generates_and_saves_recommendation(self):
        soil_test = SimpleNamespace()
        recommendation = SimpleNamespace(
            soil_test=soil_test,
            save=Mock(),
        )
        form = Mock()
        form.fields = {'soil_test': SimpleNamespace(queryset=None)}
        form.is_valid.return_value = True
        form.cleaned_data = {
            'temperature': 20.5,
            'humidity': 80,
            'rainfall': 200,
        }
        form.save.return_value = recommendation
        soil_queryset = Mock()
        soil_queryset.exists.return_value = True
        request = self.factory.post('/recommendations/')
        request.user = SimpleNamespace(is_authenticated=True)

        with (
            patch.object(views.FarmerProfile.objects, 'get', return_value=self.profile),
            patch.object(views.SoilTest.objects, 'filter', return_value=soil_queryset),
            patch.object(views, 'CropRecommendationForm', return_value=form),
            patch.object(
                views,
                'get_crop_prediction',
                return_value='rice',
            ) as predict,
        ):
            response = views.crop_recommendation(request)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(recommendation.farmer, self.profile)
        self.assertEqual(recommendation.recommended_crop, 'rice')
        recommendation.save.assert_called_once_with()
        predict.assert_called_once_with(
            soil_test,
            {
                'temperature': 20.5,
                'humidity': 80,
                'rainfall': 200,
            },
        )

    def test_missing_profile_redirects_to_profile_completion(self):
        request = self.factory.get(
            '/recommendations/',
            HTTP_HOST='localhost',
        )
        request.user = SimpleNamespace(is_authenticated=True)

        with patch.object(
            views.FarmerProfile.objects,
            'get',
            side_effect=views.FarmerProfile.DoesNotExist,
        ):
            response = views.crop_recommendation(request)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.url,
            '/accounts/profile/complete/?next=%2Frecommendations%2F',
        )
