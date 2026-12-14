from types import SimpleNamespace
from unittest.mock import Mock, patch

from django.test import RequestFactory, SimpleTestCase, override_settings

from accounts import views


class CompleteProfileTests(SimpleTestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.user = SimpleNamespace(is_authenticated=True)

    def test_missing_profile_page_renders_completion_form(self):
        profile_query = Mock()
        profile_query.exists.return_value = False
        request = self.factory.get('/accounts/profile/complete/')
        request.user = self.user
        request._messages = []

        with patch.object(
            views.FarmerProfile.objects,
            'filter',
            return_value=profile_query,
        ):
            response = views.complete_profile(request)

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Complete your farmer profile', response.content)

    @override_settings(ALLOWED_HOSTS=['localhost'])
    def test_post_creates_profile_and_returns_to_safe_next_url(self):
        profile = SimpleNamespace(save=Mock())
        form = Mock()
        form.is_valid.return_value = True
        form.save.return_value = profile
        profile_query = Mock()
        profile_query.exists.return_value = False
        request = self.factory.post(
            '/accounts/profile/complete/?next=%2Fsoil%2F',
            {'next': '/soil/'},
            HTTP_HOST='localhost',
        )
        request.user = self.user

        with (
            patch.object(
                views.FarmerProfile.objects,
                'filter',
                return_value=profile_query,
            ),
            patch.object(views, 'FarmerProfileForm', return_value=form),
        ):
            response = views.complete_profile(request)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, '/soil/')
        self.assertEqual(profile.user, self.user)
        profile.save.assert_called_once_with()
