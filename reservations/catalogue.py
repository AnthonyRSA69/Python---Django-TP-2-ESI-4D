"""Catalogue du matériel, en mémoire. Une base de données le remplacera au TP 2."""

# from dataclasses import dataclass
from django.db.models import Q, Count
from .models import Materiel

class MaterielIntrouvable(Exception):
    """Aucun matériel ne porte cette référence."""


# @dataclass(frozen=True)
# class Materiel:
#      reference: str
#      nom: str
#      categorie: str
#      en_service: bool = True


# MATERIELS = [
#     Materiel("ORD-0001", "MacBook Air M3", "ordinateurs"),
#     Materiel("ORD-0002", "ThinkPad T14", "ordinateurs"),
#     Materiel("ORD-0003", "Dell XPS 13", "ordinateurs"),
#     Materiel("CAM-0001", "Caméra Sony ZV-E10", "audiovisuel"),
#     Materiel("MIC-0001", "Micro Rode NT-USB", "audiovisuel"),
#     Materiel("VID-0001", "Vidéoprojecteur Epson", "audiovisuel", en_service=False),
#     Materiel("SAL-0101", "Salle de réunion 101", "salles"),
#     Materiel("SAL-0204", "Studio podcast 204", "salles"),
# ]


def chercher(reference: str) -> Materiel:
    """Le matériel qui porte cette référence, ou MaterielIntrouvable."""
    try :
        materiel = Materiel.objects.get(reference=reference)
    except Materiel.DoesNotExist :
        raise MaterielIntrouvable(reference)
    return materiel

def filtrer(*, texte: str = "", categorie: str = "") -> list[Materiel]:
    """Les matériels qui satisfont tous les critères donnés.

    Le texte est cherché dans le nom et dans la référence, sans tenir compte des
    majuscules ni des espaces autour. Un critère vide est ignoré.
    """
    texte= texte.strip()
    categorie= categorie.strip()
    materiel = Materiel.objects.all()
    if texte != "" :
        materiel = materiel.filter(Q(reference__icontains = texte) | Q(nom__icontains = texte))
    if categorie != "" :
        materiel = materiel.filter(categorie__slug=categorie)
    return materiel


def compter_par_categorie() -> dict[str, int]:
    """Nombre de matériels de chaque catégorie, par ordre alphabétique."""
    resultat = (Materiel.objects.values("categorie__slug").annotate(nombre=Count("id")).order_by("categorie__slug"))
    return {
        ligne["categorie__slug"]: ligne["nombre"]
        for ligne in resultat
    }