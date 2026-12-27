from django.urls import path
from . import views

app_name = "catalogue"

urlpatterns = [
    path("", views.liste, name="liste"),
    path("categories/", views.liste_categories, name="categories"),
    path(
        "categories/nouvelle/",
        views.categorie_creer,
        name="categorie_creer"
    ),
    path(
        "categorie/<int:pk>/",
        views.ressources_par_categorie,
        name="ressources_categorie"
    ),
    path("auteur/<int:pk>/", views.par_auteur, name="par_auteur"),
    path("nouvelle/", views.creer, name="creer"),
    path("<int:pk>/modifier/", views.modifier, name="modifier"),
    path("<int:pk>/supprimer/", views.supprimer, name="supprimer"),
    path("<int:pk>/", views.detail, name="detail"),
]