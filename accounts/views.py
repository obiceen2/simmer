from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from cooks.models import CategoryRanking
from .forms import OnboardingForm, ProfileEditForm, SignUpForm

User = get_user_model()


def signup(request):
    if request.user.is_authenticated:
        return redirect("core:home")
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user, backend="django.contrib.auth.backends.ModelBackend")
            messages.success(request, "Welcome to Simmer! Let's set up your profile.")
            return redirect("accounts:onboarding")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})


@login_required
def onboarding(request):
    if request.method == "POST":
        form = OnboardingForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            user = form.save(commit=False)
            user.onboarding_complete = True
            user.save()
            form.save_m2m()
            messages.success(request, "Profile ready. Happy cooking!")
            return redirect("core:home")
    else:
        form = OnboardingForm(instance=request.user)
    return render(request, "accounts/onboarding.html", {"form": form})


def profile(request, username):
    profile_user = get_object_or_404(User, username__iexact=username)
    cook_logs = profile_user.cook_logs.select_related("recipe").all()
    rankings = (
        CategoryRanking.objects.filter(user=profile_user)
        .select_related("category", "recipe")
        .order_by("category__name", "position")
    )
    rankings_by_category = {}
    for ranking in rankings:
        rankings_by_category.setdefault(ranking.category, []).append(ranking)
    context = {
        "profile_user": profile_user,
        "cook_logs": cook_logs,
        "rankings_by_category": rankings_by_category,
        "is_own_profile": request.user.is_authenticated and request.user == profile_user,
    }
    return render(request, "accounts/profile.html", context)


@login_required
def my_profile(request):
    return redirect("accounts:profile", username=request.user.username)


@login_required
def profile_edit(request):
    if request.method == "POST":
        form = ProfileEditForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("accounts:profile", username=request.user.username)
    else:
        form = ProfileEditForm(instance=request.user)
    return render(request, "accounts/profile_edit.html", {"form": form})
