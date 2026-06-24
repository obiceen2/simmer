from django.shortcuts import get_object_or_404, render

from .models import Recipe


def recipe_detail(request, pk):
    """Placeholder recipe detail page.

    Renders core recipe fields from the DB. Save-to-'Want to Cook', ratings,
    and related cook logs arrive in Sprints 2-4.
    """
    recipe = get_object_or_404(Recipe, pk=pk)
    return render(request, "recipes/recipe_detail.html", {"recipe": recipe})
