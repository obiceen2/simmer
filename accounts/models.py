from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model.

    Sprint 0 only defines the schema. Onboarding logic (setting display name,
    avatar, favorite categories) arrives in Sprint 1.
    """

    display_name = models.CharField(max_length=80, blank=True)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    favorite_categories = models.ManyToManyField(
        "recipes.FoodCategory",
        related_name="fans",
        blank=True,
    )
    is_private = models.BooleanField(
        default=False,
        help_text="Reserved for Sprint 7 privacy controls.",
    )
    onboarding_complete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def get_absolute_url(self):
        from django.urls import reverse

        return reverse("accounts:profile", args=[self.username])

    @property
    def cook_count(self):
        return self.cook_logs.count()

    @property
    def follower_count(self):
        return self.followers.count()

    @property
    def following_count(self):
        return self.following.count()

    def __str__(self):
        return self.display_name or self.username
