from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import FoodCategory, Recipe


def recipe_list(request):
    """Search recipes and browse by category.

    Query params:
        q        - free-text search over title, description, ingredients, cuisine
        category - FoodCategory slug to filter by
    """
    recipes = Recipe.objects.select_related("category").all()
    query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "").strip()

    if query:
        recipes = recipes.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(ingredients__icontains=query)
            | Q(cuisine__icontains=query)
        )
    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(FoodCategory, slug=category_slug)
        recipes = recipes.filter(category=selected_category)

    context = {
        "recipes": recipes,
        "query": query,
        "categories": FoodCategory.objects.all(),
        "selected_category": selected_category,
    }
    return render(request, "recipes/recipe_list.html", context)


def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe.objects.select_related("category"), pk=pk)
    saved = (
        request.user.is_authenticated
        and recipe.saved_by.filter(pk=request.user.pk).exists()
    )
    user_logged_count = 0
    if request.user.is_authenticated:
        user_logged_count = recipe.cook_logs.filter(user=request.user).count()
    context = {
        "recipe": recipe,
        "saved": saved,
        "user_logged_count": user_logged_count,
    }
    return render(request, "recipes/recipe_detail.html", context)


@login_required
@require_POST
def toggle_save(request, pk):
    """Add/remove a recipe from the user's 'Want to Cook' list."""
    recipe = get_object_or_404(Recipe, pk=pk)
    if recipe.saved_by.filter(pk=request.user.pk).exists():
        recipe.saved_by.remove(request.user)
    else:
        recipe.saved_by.add(request.user)
    next_url = request.POST.get("next") or recipe.get_absolute_url()
    return redirect(next_url)
