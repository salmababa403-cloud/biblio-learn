from django.contrib import admin
from .models import Categorie, Ressource

@admin.register(Ressource)
class RessourceAdmin(admin.ModelAdmin):
    list_display = (
        "titre",
        "type_ressource",
        "categorie",
        "annee",
        "disponible",
        "nb_exemplaires",
    )
    list_filter = ("type_ressource", "categorie", "disponible")
    search_fields = ("titre", "resume")
    list_editable = ("disponible",)