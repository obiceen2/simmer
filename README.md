# Simmer — Cooking App (Django MVP)

Track the meals you cook, build Beli-style category rankings, and follow friends.
This repo is the **Django web MVP** that will later be ported to mobile (Flutter).

> **Status: Sprint 0 — Foundation.** This is the app skeleton: navigable
> placeholder pages, the core data models, admin access, and sample data.
> No authentication, search, logging, rankings, or feed logic yet — those
> arrive in later sprints.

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

## Pages

| URL | Page | Notes |
|-----|------|-------|
| `/` | Landing | Sign Up / Log In are placeholders (Sprint 1) |
| `/home/` | Home / Feed | Empty state (Sprint 6) |
| `/search/` | Recipe search | Shows seed recipes; real search Sprint 2 |
| `/recipes/<id>/` | Recipe detail | Renders DB fields |
| `/want-to-cook/` | Saved recipes | Empty state (Sprint 2) |
| `/profile/` | Profile | Stats/rankings/history placeholders |
| `/settings/` | Settings | Lists future controls |
| `/admin/` | Django admin | Inspect/edit all models |

## Data models (Sprint 0)

- `accounts.User` — custom user with `display_name`, `avatar`, `favorite_categories`, `is_private`
- `recipes.FoodCategory` — taxonomy for browsing/rankings
- `recipes.Recipe` — title, ingredients, cuisine, category, source URL, image, `saved_by`
- `cooks.CookLog` — user + recipe, notes, photo, rating
- `cooks.CategoryRanking` — per-category recipe ranking with unique score/recipe constraints
- `social.Follow` — directed follow relationship (no self-follow, unique pairs)

## Sample accounts

After `seed_data`, two users exist (password `password123`, dev only):
`alice` and `bob`.

## Out of scope for Sprint 0

Auth, onboarding, real search, cook logging UI, ranking logic, feed, likes,
comments, notifications, leaderboards. See the sprint roadmap for sequencing.
