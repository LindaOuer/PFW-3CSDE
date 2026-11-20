from django.db import models


# Create your models here.
class Classe(models.Model):
    name = models.CharField(max_length=50, unique=True)
    
    def __str__ (self):
        return f"{self.name}"

class Student(models.Model):
    cin = models.CharField(max_length=8, unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    dOb = models.DateField()
    level = models.CharField(choices=[('1CS', '1CS'), ('2CS', '2CS'), ('3CS', '3CS')], max_length=3, default='1CS')
    adress = models.CharField(max_length=100, blank=True, null=True)
    
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='students')
    
    def __str__ (self):
        return f"{self.first_name} {self.last_name} ({self.cin})"
    
