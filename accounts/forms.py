from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from recipes.models import FoodCategory

User = get_user_model()


class SignUpForm(UserCreationForm):
    """Email + username + password signup."""

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email")

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class OnboardingForm(forms.ModelForm):
    """Collected right after signup: personalize the account."""

    favorite_categories = forms.ModelMultipleChoiceField(
        queryset=FoodCategory.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = User
        fields = ("username", "display_name", "avatar", "favorite_categories")

    def clean_username(self):
        username = self.cleaned_data["username"]
        qs = User.objects.filter(username__iexact=username).exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("That username is taken.")
        return username


class ProfileEditForm(forms.ModelForm):
    favorite_categories = forms.ModelMultipleChoiceField(
        queryset=FoodCategory.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = User
        fields = ("display_name", "bio", "avatar", "favorite_categories", "is_private")
