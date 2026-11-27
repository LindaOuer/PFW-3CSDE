from django.db import models
from EntrepriseApp.models import Entreprise
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
# Create your models here
def validate_date(value):
    from django.utils import timezone
    if value < timezone.now().date():
           raise ValidationError("La date souhaitée ne peut pas être antérieure à la date actuelle.")

class Expedition(models.Model):
    reference = models.CharField(max_length=50,primary_key=True) 
    ville_depart = models.CharField(max_length=30)
    ville_arrivee = models.CharField(max_length=30)
    date_souhaitee = models.DateField(validators=[validate_date])
    description = models.TextField()
    poids_Kg =models.DecimalField(max_digits=10, decimal_places=3,validators=[MinValueValidator(0.01,message="Le poids doit être supérieur à 0.01 kg")])
    status = models.CharField(choices=[('en_cours','En cours'),('livre','Livre'),('annulee','Annulée'),('atribuee','Attribuée'),('publiee','Publiée')],max_length=10,default='publiee')
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)
    entreprise = models.ForeignKey(Entreprise,on_delete=models.CASCADE,related_name='expeditions')

    def clean(self):
        super().clean()
        if self.ville_depart == self.ville_arrivee:
            raise ValidationError("La ville de départ et la ville d'arrivée ne peuvent pas être identiques.")
        if self.date_souhaitee < self.created_at.date():
            raise ValidationError("La date souhaitée ne peut pas être antérieure à la date de création de l'expédition.")
        if self.entreprise and self.entreprise.type_entreprise != 'ch':
            raise ValidationError("L'entreprise associée à l'expédition doit être de type 'Chargeur'.") 
        
    def __str__(self):    
        return self.reference
    class Meta:
        ordering = ['-created_at']  