"""Ranking helpers for the Beli-style per-category ranking system.

`position` (1 = best) is the source of truth for ordering. Scores are derived
from position and spread across a 0-10 scale, and are guaranteed unique within
a (user, category) so the database's unique-score constraint always holds.

Every mutation rebuilds the category's rankings from an ordered list of recipe
ids inside a transaction. Rebuilding from scratch sidesteps any transient
unique-constraint collisions that in-place score shuffling would risk.
"""

from decimal import Decimal

from django.db import transaction

from .models import CategoryRanking


def _score_for(index: int, total: int) -> Decimal:
    """Evenly spread scores from 10.0 (best) down to 0.0 (worst)."""
    if total <= 1:
        return Decimal("10.0")
    raw = 10.0 * (total - 1 - index) / (total - 1)
    return Decimal(str(round(raw, 1)))


def _current_order(user, category) -> list[int]:
    return list(
        CategoryRanking.objects.filter(user=user, category=category)
        .order_by("position", "pk")
        .values_list("recipe_id", flat=True)
    )


@transaction.atomic
def _rebuild(user, category, ordered_recipe_ids: list[int]) -> None:
    """Recreate a category's rankings in the given order with unique scores."""
    CategoryRanking.objects.filter(user=user, category=category).delete()
    total = len(ordered_recipe_ids)
    used: set[Decimal] = set()
    rows = []
    for index, recipe_id in enumerate(ordered_recipe_ids):
        score = _score_for(index, total)
        while score in used:
            score -= Decimal("0.1")
        used.add(score)
        rows.append(
            CategoryRanking(
                user=user,
                category=category,
                recipe_id=recipe_id,
                position=index + 1,
                score=score,
            )
        )
    CategoryRanking.objects.bulk_create(rows)


def recompute_scores(user, category) -> None:
    _rebuild(user, category, _current_order(user, category))


def insert_ranking(user, category, recipe, position: int) -> None:
    order = _current_order(user, category)
    position = max(1, min(position, len(order) + 1))
    order.insert(position - 1, recipe.pk)
    _rebuild(user, category, order)


def move_ranking(ranking: CategoryRanking, direction: str) -> None:
    user, category = ranking.user, ranking.category
    order = _current_order(user, category)
    try:
        index = order.index(ranking.recipe_id)
    except ValueError:
        return
    if direction == "up" and index > 0:
        order[index - 1], order[index] = order[index], order[index - 1]
    elif direction == "down" and index < len(order) - 1:
        order[index + 1], order[index] = order[index], order[index + 1]
    else:
        return
    _rebuild(user, category, order)


def remove_ranking(ranking: CategoryRanking) -> None:
    user, category = ranking.user, ranking.category
    order = _current_order(user, category)
    if ranking.recipe_id in order:
        order.remove(ranking.recipe_id)
    _rebuild(user, category, order)
