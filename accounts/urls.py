from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("signup/", views.signup, name="signup"),
    path("onboarding/", views.onboarding, name="onboarding"),
    path("profile/edit/", views.profile_edit, name="profile_edit"),
    path("me/", views.my_profile, name="my_profile"),
    path("u/<str:username>/", views.profile, name="profile"),
]
