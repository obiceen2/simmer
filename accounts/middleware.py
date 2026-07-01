from django.shortcuts import redirect
from django.urls import reverse


class OnboardingMiddleware:
    """Redirect logged-in users who haven't finished onboarding.

    Skips admin, static/media, logout, and the onboarding page itself so users
    can always complete (or step away from) the flow.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = getattr(request, "user", None)
        if user and user.is_authenticated and not user.onboarding_complete:
            path = request.path
            allowed_prefixes = ("/admin/", "/static/", "/media/")
            allowed_names = {
                reverse("accounts:onboarding"),
                reverse("logout"),
            }
            if not path.startswith(allowed_prefixes) and path not in allowed_names:
                return redirect("accounts:onboarding")
        return self.get_response(request)
