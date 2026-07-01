"""Create sample data so placeholder pages have something to show.

Idempotent: safe to run multiple times. Run with:

    python manage.py seed_data
"""

from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from cooks.models import CategoryRanking, CookLog
from recipes.models import FoodCategory, Recipe
from social.models import Follow

User = get_user_model()

CATEGORIES = ["Pasta", "Tacos", "Curry", "Salads", "Desserts"]

RECIPES = [
    {
        "title": "Chicken Alfredo",
        "cuisine": "Italian",
        "category": "Pasta",
        "ingredients": "Fettuccine, chicken, cream, parmesan, butter, garlic",
        "source_url": "https://example.com/chicken-alfredo",
    },
    {
        "title": "Carbonara",
        "cuisine": "Italian",
        "category": "Pasta",
        "ingredients": "Spaghetti, eggs, pancetta, pecorino, black pepper",
        "source_url": "https://example.com/carbonara",
    },
    {
        "title": "Carnitas Tacos",
        "cuisine": "Mexican",
        "category": "Tacos",
        "ingredients": "Pork shoulder, corn tortillas, onion, cilantro, lime",
        "source_url": "https://example.com/carnitas-tacos",
    },
    {
        "title": "Thai Green Curry",
        "cuisine": "Thai",
        "category": "Curry",
        "ingredients": "Coconut milk, green curry paste, chicken, basil, eggplant",
        "source_url": "https://example.com/thai-green-curry",
    },
    {
        "title": "Caesar Salad",
        "cuisine": "American",
        "category": "Salads",
        "ingredients": "Romaine, croutons, parmesan, anchovy, lemon, garlic",
        "source_url": "https://example.com/caesar-salad",
    },
]


class Command(BaseCommand):
    help = "Seed the database with sample users, recipes, cook logs, and rankings."

    @transaction.atomic
    def handle(self, *args, **options):
        categories = {}
        for name in CATEGORIES:
            cat, _ = FoodCategory.objects.get_or_create(name=name)
            categories[name] = cat
        self.stdout.write(self.style.SUCCESS(f"Categories ready: {len(categories)}"))

        recipes = {}
        for data in RECIPES:
            recipe, _ = Recipe.objects.get_or_create(
                title=data["title"],
                defaults={
                    "cuisine": data["cuisine"],
                    "category": categories[data["category"]],
                    "ingredients": data["ingredients"],
                    "source_url": data["source_url"],
                    "description": f"A tasty {data['cuisine']} dish.",
                },
            )
            recipes[data["title"]] = recipe
        self.stdout.write(self.style.SUCCESS(f"Recipes ready: {len(recipes)}"))

        alice = self._make_user("alice", "Alice Cook", "alice@example.com")
        bob = self._make_user("bob", "Bob Baker", "bob@example.com")

        alice.favorite_categories.set([categories["Pasta"], categories["Curry"]])
        bob.favorite_categories.set([categories["Tacos"]])

        CookLog.objects.get_or_create(
            user=alice,
            recipe=recipes["Chicken Alfredo"],
            defaults={"notes": "Came out creamy. Used extra garlic.", "rating": Decimal("8.5")},
        )
        CookLog.objects.get_or_create(
            user=bob,
            recipe=recipes["Carnitas Tacos"],
            defaults={"notes": "Crispy edges were perfect.", "rating": Decimal("9.0")},
        )

        CategoryRanking.objects.get_or_create(
            user=alice,
            category=categories["Pasta"],
            recipe=recipes["Chicken Alfredo"],
            defaults={"score": Decimal("8.5"), "position": 1},
        )
        CategoryRanking.objects.get_or_create(
            user=alice,
            category=categories["Pasta"],
            recipe=recipes["Carbonara"],
            defaults={"score": Decimal("9.2"), "position": 0},
        )

        Follow.objects.get_or_create(follower=bob, following=alice)

        self.stdout.write(self.style.SUCCESS("Sample users, cook logs, rankings, and follows ready."))
        self.stdout.write(
            self.style.WARNING(
                "Sample users created with password 'password123' (dev only)."
            )
        )

    def _make_user(self, username, display_name, email):
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "display_name": display_name,
                "email": email,
                "onboarding_complete": True,
            },
        )
        if created:
            user.set_password("password123")
            user.save()
        return user
