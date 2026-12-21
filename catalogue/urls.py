from django.urls import path
from . import views

app_name = "catalogue"

urlpatterns = [
    path("", views.liste, name="liste"),
    path("categories/", views.liste_categories, name="categories"),
    path("categorie/<int:pk>/", views.ressources_par_categorie, name="ressources_categorie"),
    path("<int:pk>/", views.detail, name="detail"),
    path("auteur/<int:pk>/", views.par_auteur, name="par_auteur"),
    
]
