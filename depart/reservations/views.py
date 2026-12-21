from django.http import Http404, HttpResponse
from django.shortcuts import render

from .catalogue import MaterielIntrouvable, chercher, compter_par_categorie, filtrer


def etat(request):
    return HttpResponse("OK", content_type="text/plain")


def catalogue(request):
    q = request.GET.get("q", "")
    return render(
        request,
        "reservations/catalogue.html",
        {
            "titre": "Catalogue",
            "materiels": filtrer(texte=q),
            "categories": compter_par_categorie(),
            "q": q,
        },
    )


def par_categorie(request, nom):
    categories = compter_par_categorie()
    if nom not in categories:
        raise Http404(f"Catégorie inconnue : {nom}")
    return render(
        request,
        "reservations/catalogue.html",
        {
            "titre": nom.capitalize(),
            "materiels": filtrer(categorie=nom),
            "categories": categories,
        },
    )


def fiche(request, reference):
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable:
        raise Http404(f"Matériel inconnu : {reference}")
    return render(request, "reservations/materiel.html", {"materiel": materiel})
