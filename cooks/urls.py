from django.urls import path

from . import views

app_name = "cooks"

urlpatterns = [
    # Cook logging
    path("log/<int:recipe_pk>/", views.cook_create, name="create"),
    path("log/<int:pk>/edit/", views.cook_edit, name="edit"),
    path("log/<int:pk>/delete/", views.cook_delete, name="delete"),
    # Rankings
    path("rankings/", views.rankings, name="rankings"),
    path("rankings/<slug:slug>/", views.ranking_editor, name="ranking_editor"),
    path("rank/add/<int:recipe_pk>/", views.rank_add, name="rank_add"),
    path("rank/<int:pk>/move/<str:direction>/", views.rank_move, name="rank_move"),
    path("rank/<int:pk>/remove/", views.rank_remove, name="rank_remove"),
]
