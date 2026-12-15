
# class EntrepriseForm(forms.Form):
#     nom = forms.CharField(max_length=100)
#     adresse = forms.Textarea()
#     email = forms.EmailField()
#     telephone = forms.CharField(max_length=20)
#     date_creation = forms.DateField(widget=forms.SelectDateWidget())
from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Entreprise, Utilisateur


class EntrepriseForm(forms.ModelForm):
    class Meta:
        model = Entreprise
        fields = '__all__'
        exclude = ('created_at', 'updated_at')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault('class', 'check')
            else:
                field.widget.attrs.setdefault('class', 'form-control')

