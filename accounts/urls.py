
from django.urls import path
from . import views

urlpatterns = [

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'dashboard/',
        views.farmer_dashboard,
        name='farmer_dashboard'
    ),

    path(
        'profile/complete/',
        views.complete_profile,
        name='complete_profile'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

]
