from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("username", "display_name", "email", "is_staff", "created_at")
    search_fields = ("username", "display_name", "email")
    filter_horizontal = ("favorite_categories", "groups", "user_permissions")

    fieldsets = BaseUserAdmin.fieldsets + (
        (
            "Cooking profile",
            {
                "fields": (
                    "display_name",
                    "bio",
                    "avatar",
                    "favorite_categories",
                    "is_private",
                )
            },
        ),
    )
