from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class FoodCategory(models.Model):
    """Taxonomy for browsing and (later) category rankings."""

    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=90, unique=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "food categories"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Recipe(models.Model):
    """A recipe users can discover, save, and cook.

    Search, browse, and 'Want to Cook' behavior land in Sprint 2; Sprint 0
    just establishes the schema and admin access.
    """

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    ingredients = models.TextField(
        blank=True,
        help_text="Free text for now; structured ingredients can come later.",
    )
    cuisine = models.CharField(max_length=80, blank=True)
    category = models.ForeignKey(
        FoodCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="recipes",
    )
    source_url = models.URLField(blank=True)
    image = models.ImageField(upload_to="recipes/", blank=True, null=True)
    saved_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="want_to_cook",
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def get_absolute_url(self):
        return reverse("recipes:detail", args=[self.pk])

    @property
    def average_rating(self):
        """Average of all users' cook-log ratings for this recipe."""
        from django.db.models import Avg

        result = self.cook_logs.aggregate(avg=Avg("rating"))["avg"]
        return round(result, 1) if result is not None else None

    @property
    def times_cooked(self):
        return self.cook_logs.count()

    def __str__(self):
        return self.title
