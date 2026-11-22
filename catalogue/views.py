from django.shortcuts import get_object_or_404, render

from .models import Ressource, Categorie
def liste(request):
    recherche = request.GET.get("q", "")

    ressources = Ressource.objects.select_related("categorie")

    if recherche:
        ressources = ressources.filter(titre__icontains=recherche)

    return render(request, "catalogue/liste.html", {
        "ressources": ressources,
        "recherche": recherche,
    })

def liste_categories(request):
    categories = Categorie.objects.all()

    return render(request, "catalogue/categories.html", {
        "categories": categories,
    })

def ressources_par_categorie(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    ressources = Ressource.objects.filter(categorie=categorie)

    return render(request, "catalogue/ressources_categorie.html", {
        "categorie": categorie,
        "ressources": ressources,
    })

def detail(request, pk):
    ressource = get_object_or_404(Ressource, pk=pk)
    return render(request, "catalogue/detail.html", {"ressource": ressource})
