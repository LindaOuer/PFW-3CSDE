from django.db import models
from EntrepriseApp.models import Entreprise
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError

from ExpeditionApp.models import Expedition

# Create your models here.
class Vehicule(models.Model):
    matricule = models.CharField(max_length=15,unique=True)
    typevehicule = models.CharField(choices=[('camion','Camion'),('camionnette','Camionnette'),('fourgon','Fourgon'),('semi','Semi')],max_length=30)
    capacite_Kg = models.PositiveIntegerField(validators=[MinValueValidator(4500,message="La capacité doit être supérieure à 0 kg")])
    disponible = models.BooleanField(default=True)
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)
    entreprise = models.ForeignKey(Entreprise,on_delete=models.CASCADE,related_name='vehicules')
    def clean(self):
            super().clean()
            if self.entreprise and self.entreprise.type_entreprise != 'tr':
                raise ValidationError("L'entreprise associée à l'expédition doit être de type 'Transporteur'.") 
    def __str__(self):
        return self.matricule
    
class Offre(models.Model):
    date_proposition = models.DateField()
    delai_jour = models.IntegerField()
    prix = models.DecimalField(max_digits=10, decimal_places=3)
    status= models.CharField(choices=[('proposer','Proposer'),('acceptee','Acceptée'),('refusee','Refusée'),('retiree','Retirée')],max_length=10,default='en_attente')
 
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)
    transporteur = models.ForeignKey(Entreprise,on_delete=models.CASCADE,related_name='offres')
    expedition = models.ForeignKey(Expedition,on_delete=models.CASCADE,related_name='offres')
    vehicule = models.ForeignKey(Vehicule,on_delete=models.CASCADE,related_name='offres')
    def clean(self):
        super().clean()
        if self.transporteur and self.transporteur.type_entreprise != 'tr':
            raise ValidationError("L'entreprise associée à l'expédition doit être de type 'Transporteur'.") 
        if self.vehicule and self.transporteur and self.vehicule.entreprise_id != self.transporteur_id:
            raise ValidationError("Le véhicule doit appartenir à l'entreprise transporteur associée à l'offre.")
        if self.expedition and self.expedition.status != 'publiee':
            raise ValidationError("L'expédition associée à l'offre doit être publiée.")
        