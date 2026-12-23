# À vous : les modèles de Campus (parties A et C).
from django.db import models
from django.db.models import Q,F
from django.urls import reverse
from django.conf import settings
from django.core.validators import RegexValidator

class Categorie(models.Model):
    nom = models.CharField(max_length=60)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["nom"]

    def __str__(self):
        return f"{self.nom}"

class MaterielQuerySet(models.QuerySet):
    def libres(self, debut, fin):
        reservations = Reservation.objects.actives().chevauchant(debut, fin)
        reservations = reservations.filter(materiel_id=models.OuterRef("pk"))
        return self.filter(etat=self.model.Etat.EN_SERVICE).exclude(models.Exists(reservations))

class Materiel(models.Model):
    class Etat(models.TextChoices):
        EN_SERVICE = "en_service", "En service"
        MAINTENANCE = "maintenance", "En maintenance"
        RETIRE = "retire","Retiré"

    class Meta:
        ordering = ["nom", "reference"]

    reference = models.CharField(max_length=8,unique=True,validators=[RegexValidator(regex=r'^[A-Z]{3}-\d{4}$',message="Enter a valid registration number in the format ABC-1234.")])
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT ,related_name="materiels")
    etat = models.CharField(default=Etat.EN_SERVICE,choices=Etat.choices)
    objects = MaterielQuerySet.as_manager()

    def __str__(self):
        return f"{self.nom} ({self.reference})"

    def get_absolute_url(self):
        return reverse("reservations:materiel", args=[self.reference])

    def en_dict(self):
        return {
            "reference": self.reference,
            "nom": self.nom,
            "categorie": self.categorie.slug,
            "en_service": self.etat == self.Etat.EN_SERVICE,
        }


class ReservationQuerySet(models.QuerySet):
    def actives(self):
        return self.filter(statut__in=[self.model.Statut.EN_ATTENTE, self.model.Statut.VALIDEE])

    def chevauchant(self, debut, fin):
        return self.filter(debut__lte=fin, fin__gte=debut)

class Reservation(models.Model):
    class Statut(models.TextChoices):
            EN_ATTENTE = "en_attente", "En attente"
            VALIDEE = "validee", "Validée"
            REFUSEE = "refusee","Refusée"
            ANNULEE = "annulee", "Annulée"

    materiel = models.ForeignKey(Materiel, on_delete=models.PROTECT, related_name="reservations")
    emprunteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reservations")
    debut = models.DateField()
    fin = models.DateField()
    motif = models.CharField(max_length=200)
    statut = models.CharField(default=Statut.EN_ATTENTE)
    creee_le = models.DateTimeField(auto_now_add=True)
    objects = ReservationQuerySet.as_manager()

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(fin__gte=F("debut")),
                name="fin_apres_ou_egale_debut"
            )
        ]

