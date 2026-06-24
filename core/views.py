from django.shortcuts import render

from recipes.models import Recipe


def landing(request):
    return render(request, "core/landing.html")


def home(request):
    """Placeholder feed destination (real feed: Sprint 6)."""
    return render(request, "core/home.html")


def search(request):
    """Placeholder recipe search (real search: Sprint 2).

    Shows a few sample recipes so the page isn't empty during development.
    """
    recipes = Recipe.objects.all()[:12]
    return render(request, "core/search.html", {"recipes": recipes})


def profile(request):
    """Placeholder profile (real profile/history/rankings: Sprints 3-5)."""
    return render(request, "core/profile.html")


def settings_page(request):
    """Placeholder settings (real account controls: Sprints 7 & 9)."""
    return render(request, "core/settings.html")


def want_to_cook(request):
    """Placeholder saved-recipes list (real save flow: Sprint 2)."""
    return render(request, "core/want_to_cook.html")


def handler404(request, exception):
    return render(request, "404.html", status=404)
