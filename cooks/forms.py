from django import forms

from recipes.models import FoodCategory
from .models import CookLog


class CookLogForm(forms.ModelForm):
    """'I Made This' form: notes, photo, and a 0-10 rating."""

    class Meta:
        model = CookLog
        fields = ("notes", "photo", "rating")
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 4, "placeholder": "How did it go?"}),
            "rating": forms.NumberInput(attrs={"step": "0.1", "min": "0", "max": "10"}),
        }


class RankAddForm(forms.Form):
    """Add a recipe to a category ranking at a chosen position."""

    category = forms.ModelChoiceField(queryset=FoodCategory.objects.all())
    position = forms.IntegerField(
        min_value=1,
        label="Insert at rank (1 = best)",
        help_text="Where should this sit relative to your existing picks?",
    )
