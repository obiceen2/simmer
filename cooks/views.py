from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from recipes.models import FoodCategory, Recipe
from . import ranking as ranking_logic
from .forms import CookLogForm, RankAddForm
from .models import CategoryRanking, CookLog


# --- Sprint 3: cook logging ---------------------------------------------------

@login_required
def cook_create(request, recipe_pk):
    recipe = get_object_or_404(Recipe, pk=recipe_pk)
    if request.method == "POST":
        form = CookLogForm(request.POST, request.FILES)
        if form.is_valid():
            log = form.save(commit=False)
            log.user = request.user
            log.recipe = recipe
            log.save()
            messages.success(request, f"Logged your cook of {recipe.title}!")
            return redirect("accounts:my_profile")
    else:
        form = CookLogForm()
    return render(request, "cooks/cook_form.html", {"form": form, "recipe": recipe})


@login_required
def cook_edit(request, pk):
    log = get_object_or_404(CookLog, pk=pk, user=request.user)
    if request.method == "POST":
        form = CookLogForm(request.POST, request.FILES, instance=log)
        if form.is_valid():
            form.save()
            messages.success(request, "Cook log updated.")
            return redirect("accounts:my_profile")
    else:
        form = CookLogForm(instance=log)
    return render(
        request, "cooks/cook_form.html", {"form": form, "recipe": log.recipe, "editing": True}
    )


@login_required
def cook_delete(request, pk):
    log = get_object_or_404(CookLog, pk=pk, user=request.user)
    if request.method == "POST":
        log.delete()
        messages.success(request, "Cook log deleted.")
        return redirect("accounts:my_profile")
    return render(request, "cooks/cook_confirm_delete.html", {"log": log})


# --- Sprint 4: rankings -------------------------------------------------------

@login_required
def rankings(request):
    """Overview of the current user's rankings, grouped by category."""
    qs = (
        CategoryRanking.objects.filter(user=request.user)
        .select_related("category", "recipe")
        .order_by("category__name", "position")
    )
    by_category = {}
    for r in qs:
        by_category.setdefault(r.category, []).append(r)
    return render(request, "cooks/rankings.html", {"by_category": by_category})


@login_required
def ranking_editor(request, slug):
    category = get_object_or_404(FoodCategory, slug=slug)
    items = (
        CategoryRanking.objects.filter(user=request.user, category=category)
        .select_related("recipe")
        .order_by("position")
    )
    return render(
        request,
        "cooks/ranking_editor.html",
        {"category": category, "items": items},
    )


@login_required
def rank_add(request, recipe_pk):
    recipe = get_object_or_404(Recipe, pk=recipe_pk)
    existing_count = 0
    initial_category = recipe.category

    if request.method == "POST":
        form = RankAddForm(request.POST)
        if form.is_valid():
            category = form.cleaned_data["category"]
            position = form.cleaned_data["position"]
            # Conflict detection: a recipe can be ranked only once per category.
            if CategoryRanking.objects.filter(
                user=request.user, category=category, recipe=recipe
            ).exists():
                messages.warning(
                    request,
                    f"{recipe.title} is already ranked in {category.name}. "
                    "Adjust it in the ranking editor instead.",
                )
                return redirect("cooks:ranking_editor", slug=category.slug)
            ranking_logic.insert_ranking(request.user, category, recipe, position)
            messages.success(
                request, f"Added {recipe.title} to your {category.name} ranking."
            )
            return redirect("cooks:ranking_editor", slug=category.slug)
    else:
        form = RankAddForm(initial={"category": initial_category, "position": 1})

    if initial_category:
        existing_count = CategoryRanking.objects.filter(
            user=request.user, category=initial_category
        ).count()

    return render(
        request,
        "cooks/rank_add.html",
        {"form": form, "recipe": recipe, "existing_count": existing_count},
    )


@login_required
@require_POST
def rank_move(request, pk, direction):
    ranking = get_object_or_404(CategoryRanking, pk=pk, user=request.user)
    if direction in {"up", "down"}:
        ranking_logic.move_ranking(ranking, direction)
    return redirect("cooks:ranking_editor", slug=ranking.category.slug)


@login_required
@require_POST
def rank_remove(request, pk):
    ranking = get_object_or_404(CategoryRanking, pk=pk, user=request.user)
    slug = ranking.category.slug
    ranking_logic.remove_ranking(ranking)
    messages.success(request, "Removed from ranking.")
    return redirect("cooks:ranking_editor", slug=slug)
