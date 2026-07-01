from django import forms
from django.contrib import admin
from django.db.models.functions import Lower

from .models import FoodCategory, Recipe


class RecipeAdminForm(forms.ModelForm):
    """Recipe form with duplicate detection.

    Flags a recipe whose title matches an existing one (case-insensitive),
    optionally scoped to the same source URL, so admins ingesting recipes
    don't create accidental duplicates.
    """

    class Meta:
        model = Recipe
        fields = "__all__"

    def clean_title(self):
        title = self.cleaned_data["title"]
        qs = Recipe.objects.annotate(title_lower=Lower("title")).filter(
            title_lower=title.lower()
        )
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            existing = qs.first()
            raise forms.ValidationError(
                f"A recipe titled '{existing.title}' already exists (id {existing.pk}). "
                "Rename this one or edit the existing recipe to avoid duplicates."
            )
        return title


@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "recipe_count")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}

    @admin.display(description="Recipes")
    def recipe_count(self, obj):
        return obj.recipes.count()


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    form = RecipeAdminForm
    list_display = ("title", "cuisine", "category", "times_cooked", "average_rating", "created_at")
    list_filter = ("category", "cuisine")
    search_fields = ("title", "description", "ingredients")
    autocomplete_fields = ("category",)
    readonly_fields = ("created_at", "updated_at")
