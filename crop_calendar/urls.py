from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.crop_calendar_dashboard,
        name='crop_calendar_dashboard'
    ),

    path(
        'create/',
        views.create_crop_plan,
        name='create_crop_plan'
    ),

    path(
        'activity/add/<int:plan_id>/',
        views.add_crop_activity,
        name='add_crop_activity'
    ),

    path(
        'activity/update/<int:activity_id>/',
        views.update_activity_status,
        name='update_activity_status'
    ),
]