from django.contrib import admin

from .models import CategoryRanking, CookLog


@admin.register(CookLog)
class CookLogAdmin(admin.ModelAdmin):
    list_display = ("user", "recipe", "rating", "cooked_at")
    list_filter = ("rating", "cooked_at")
    search_fields = ("user__username", "recipe__title", "notes")
    autocomplete_fields = ("user", "recipe")


@admin.register(CategoryRanking)
class CategoryRankingAdmin(admin.ModelAdmin):
    list_display = ("user", "category", "recipe", "score", "position")
    list_filter = ("category",)
    search_fields = ("user__username", "recipe__title")
    autocomplete_fields = ("user", "category", "recipe")
