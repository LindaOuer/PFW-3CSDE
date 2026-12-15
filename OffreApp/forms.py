

from django import forms
from .models import Offre, Vehicule


class OffreForm(forms.ModelForm):
    class Meta:
        model = Offre
        fields = '__all__'
        readonly_fields = ('created_at', 'updated_at')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault('class', 'check')
            else:
                field.widget.attrs.setdefault('class', 'form-control')


class VehiculeForm(forms.ModelForm):
    class Meta:
        model = Vehicule
        exclude = ('created_at', 'updated_at')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault('class', 'check')
            else:
                field.widget.attrs.setdefault('class', 'form-control')
