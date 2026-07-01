# Simmer — Cooking App (Django MVP)

Track the meals you cook, build Beli-style category rankings, and follow friends.
This repo is the **Django web MVP** that will later be ported to mobile (Flutter).

> **Status: Sprints 0–4 complete.** The app now has working authentication and
> onboarding, recipe search/browse, "Want to Cook" saving, cook logging with
> photos/notes/ratings, profiles with cook history, and the Beli-style
> per-category ranking system. Social feed, follows, notifications, and
> leaderboards (Sprints 5–9) are not built yet.

## Features by sprint

- **Sprint 1 – Auth & onboarding:** email/username + password signup, login
  (by email or username), logout, password reset (console email in dev),
  onboarding flow (username, display name, photo, favorite categories).
  Google/Apple buttons are present but disabled — see *Social login* below.
- **Sprint 2 – Recipes:** full-text search over title/ingredients/cuisine,
  browse by category, enhanced recipe detail, save to "Want to Cook", and
  admin recipe ingestion with case-insensitive duplicate detection.
- **Sprint 3 – Cook logging:** "I Made This" with photo, notes, and a 0–10
  rating; edit and delete cook logs; profile page with cook history.
- **Sprint 4 – Rankings:** one ranking list per food category, conflict
  detection (a recipe can't be ranked twice in a category), a ranking editor
  to reorder picks, auto-derived unique scores, highlighted top recipe, and
  average recipe ratings aggregated across all cook logs.

## Tech stack

- **Python** 3.12+ (developed on 3.14)
- **Django** 6.0
- **SQLite** for local dev (Postgres planned for Sprint 1+)
- **Pillow** for image uploads

## Project structure

```
build/
├── config/          # Project settings, root URLs, wsgi/asgi
├── accounts/        # Custom User model
├── recipes/         # Recipe + FoodCategory models, recipe detail page
├── cooks/           # CookLog + CategoryRanking models
├── social/          # Follow model
├── core/            # Landing + placeholder pages, seed_data command
├── templates/       # base.html, partials, page templates
├── static/css/      # Base stylesheet
├── manage.py
├── requirements.txt
└── .env.example
```

## Local setup

```bash
# 1. Activate the virtual environment (Windows PowerShell)
.venv\Scripts\Activate.ps1
#    macOS/Linux: source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create your local env file
copy .env.example .env        # Windows
#   cp .env.example .env       # macOS/Linux

# 4. Apply database migrations
python manage.py migrate

# 5. (Optional) Load sample data
python manage.py seed_data

# 6. Create an admin account
python manage.py createsuperuser

# 7. Run the development server
python manage.py runserver
```

Then open <http://127.0.0.1:8000/>.

## Key pages

| URL | Page |
|-----|------|
| `/` | Landing (redirects to Home when logged in) |
| `/accounts/signup/` · `/login/` · `/logout/` | Auth |
| `/accounts/onboarding/` | Post-signup profile setup |
| `/password-reset/` | Password reset (email prints to console in dev) |
| `/home/` | Personal dashboard (top recipes + recent cooks) |
| `/recipes/` | Search & browse recipes |
| `/recipes/<id>/` | Recipe detail (save, "I Made This", rank) |
| `/want-to-cook/` | Saved recipes |
| `/cooks/log/<recipe_id>/` | Log a cook |
| `/cooks/rankings/` | Your category rankings |
| `/cooks/rankings/<slug>/` | Ranking editor for a category |
| `/accounts/u/<username>/` | Profile (stats, rankings, cook history) |
| `/settings/` | Account settings |
| `/admin/` | Django admin |

## Data models

- `accounts.User` — custom user with `display_name`, `bio`, `avatar`, `favorite_categories`, `is_private`, `onboarding_complete`
- `recipes.FoodCategory` — taxonomy for browsing/rankings
- `recipes.Recipe` — title, ingredients, cuisine, category, source URL, image, `saved_by` (Want to Cook)
- `cooks.CookLog` — user + recipe, notes, photo, 0–10 rating
- `cooks.CategoryRanking` — per-category recipe ranking with unique score/recipe constraints
- `social.Follow` — directed follow relationship (no self-follow, unique pairs); used in Sprint 5

## Social login (Google/Apple)

Signup/login screens show Google and Apple buttons, but they're disabled
because real OAuth needs provider credentials. To enable them, add
[`django-allauth`](https://docs.allauth.org/), configure provider client
IDs/secrets, and wire the buttons to the allauth login URLs.

## Sample accounts

After `seed_data`, two onboarded users exist (password `password123`, dev only):
`alice` and `bob`. Log in with either the username or email.

## Not built yet (Sprints 5–9)

Social graph (follow/unfollow, user search), social feed, likes/comments,
notifications, privacy controls, leaderboards, and launch polish.
