from django import forms
from django.utils import timezone

from .models import Expedition


class ExpeditionForm(forms.ModelForm):
    class Meta:
        model = Expedition
        exclude = ('created_at', 'updated_at')
        widgets = {
            'date_souhaitee': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Expedition.clean() compares with created_at, which is still empty on creation
        if self.instance.created_at is None:
            self.instance.created_at = timezone.now()
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault('class', 'check')
            else:
                field.widget.attrs.setdefault('class', 'form-control')
