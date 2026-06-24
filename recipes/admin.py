from django.contrib import admin

from .models import FoodCategory, Recipe


@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ("title", "cuisine", "category", "created_at")
    list_filter = ("category", "cuisine")
    search_fields = ("title", "description", "ingredients")
    autocomplete_fields = ("category",)
