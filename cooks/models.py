from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class CookLog(models.Model):
    """A record that a user cooked a recipe ('I Made This').

    Photo upload, notes, ratings, edit/delete flows are built in Sprint 3.
    Schema lives here from Sprint 0 so other apps can reference it.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="cook_logs",
    )
    recipe = models.ForeignKey(
        "recipes.Recipe",
        on_delete=models.CASCADE,
        related_name="cook_logs",
    )
    notes = models.TextField(blank=True)
    photo = models.ImageField(upload_to="cooks/", blank=True, null=True)
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(10)],
        help_text="0.0-10.0 scale; ranking logic arrives in Sprint 4.",
    )
    cooked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-cooked_at"]

    def __str__(self):
        return f"{self.user} cooked {self.recipe}"


class CategoryRanking(models.Model):
    """A user's ranking of a recipe within one food category (Beli-style).

    Conflict detection and the rating-adjustment flow are Sprint 4. The unique
    constraints below document the intended 'one score per slot' rule.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="rankings",
    )
    category = models.ForeignKey(
        "recipes.FoodCategory",
        on_delete=models.CASCADE,
        related_name="rankings",
    )
    recipe = models.ForeignKey(
        "recipes.Recipe",
        on_delete=models.CASCADE,
        related_name="rankings",
    )
    score = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(10)],
    )
    position = models.PositiveIntegerField(
        default=0,
        help_text="Ordinal rank within the category for this user.",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["category", "position"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "category", "recipe"],
                name="unique_user_category_recipe",
            ),
            models.UniqueConstraint(
                fields=["user", "category", "score"],
                name="unique_user_category_score",
            ),
        ]

    def __str__(self):
        return f"{self.user}: {self.recipe} ({self.category} {self.score})"
