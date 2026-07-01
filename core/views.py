from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from cooks.models import CategoryRanking


def landing(request):
    if request.user.is_authenticated:
        return redirect("core:home")
    return render(request, "core/landing.html")


@login_required
def home(request):
    """Personal dashboard. The social feed proper arrives in Sprint 6."""
    recent_cooks = (
        request.user.cook_logs.select_related("recipe").all()[:6]
    )
    top_rankings = (
        CategoryRanking.objects.filter(user=request.user, position=1)
        .select_related("category", "recipe")
        .order_by("category__name")
    )
    context = {
        "recent_cooks": recent_cooks,
        "top_rankings": top_rankings,
    }
    return render(request, "core/home.html", context)


def search(request):
    """Back-compat redirect; search now lives in the recipes app."""
    return redirect("recipes:list")


@login_required
def profile(request):
    return redirect("accounts:my_profile")


@login_required
def settings_page(request):
    return render(request, "core/settings.html")


@login_required
def want_to_cook(request):
    recipes = request.user.want_to_cook.select_related("category").all()
    return render(request, "core/want_to_cook.html", {"recipes": recipes})


def handler404(request, exception):
    return render(request, "404.html", status=404)
