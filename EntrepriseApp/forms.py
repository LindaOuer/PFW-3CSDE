
# class EntrepriseForm(forms.Form):
#     nom = forms.CharField(max_length=100)
#     adresse = forms.Textarea()
#     email = forms.EmailField()
#     telephone = forms.CharField(max_length=20)
#     date_creation = forms.DateField(widget=forms.SelectDateWidget())
from django import forms

from .models import Entreprise


class EntrepriseForm(forms.ModelForm):
    class Meta:
        model = Entreprise
        fields = '__all__'
        exclude = ('created_at', 'updated_at')