# À vous : l'administration (partie D).
from django.contrib import admin

from .models import Reservation,Materiel, Categorie

admin.site.register([Reservation, Categorie])

@admin.register(Materiel)
class MaterielAdmin(admin.ModelAdmin):
    list_display = ["reference", "nom", "categorie", "etat"]
    list_filter = ["etat"]
    search_fields = ["reference", "nom"]
