from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models


def email_validator(value):
    if not value.endswith('@gmail.com'):
        raise ValidationError("L'adresse e-mail doit se terminer par @gmail.com.")

# Create your models here.
class Utilisateur(AbstractUser):
    user_id = models.CharField(max_length=8, primary_key=True)
    email = models.EmailField(unique=True, validators=[email_validator])
    role = models.CharField(choices=[('admin', 'Admin'), ('ch', 'Chargeur'), ('tr', 'Transporteur')], max_length=5, default='ch')
    telephone = models.CharField(max_length=8, blank=True, null=True, validators = [
        MinLengthValidator(8, message="Le numéro de téléphone doit contenir exactement 8 chiffres."), 
        RegexValidator(r'^[0-9]{8}$', message="Le numéro de téléphone doit contenir exactement 8 chiffres.")
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

class Entreprise(models.Model):
    raison_sociale = models.CharField(max_length=100, unique=True)
    matricule_fiscale = models.CharField(max_length=17, unique=True, validators=[
        MinLengthValidator(17, message="Le matricule fiscale doit contenir exactement 17 caractères."), 
        RegexValidator(r'^\d{7}[/-]?[A-Za-z][/-]?[ABDNPEabdnpe][/-]?[MPCNEmpcne][/-]?\d{3}$', message="Le matricule fiscale doit contenir exactement 17 chiffres.")
    ])
    adresse = models.TextField(validators=[MinLengthValidator(20, message="L'adresse doit contenir au moins 20 caractères.")])
    type_entreprise = models.CharField(choices=[('ch', 'Chargeur'), ('tr', 'Transporteur')], max_length=5, default='ch')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
gerant = models.OneToOneField(Utilisateur, on_delete=models.CASCADE, related_name='entreprise')