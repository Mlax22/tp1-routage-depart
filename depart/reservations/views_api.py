from dataclasses import asdict

from django.http import JsonResponse

from .catalogue import MATERIELS, MaterielIntrouvable, chercher


def liste(request):
    return JsonResponse({"materiels": [asdict(m) for m in MATERIELS]})


def detail(request, reference):
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable:
        return JsonResponse({"erreur": "Matériel inconnu"}, status=404)
    return JsonResponse(asdict(materiel))
