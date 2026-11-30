from django.contrib import admin
from django.utils import timezone

from .models import Expedition

# Register your models here.

class EnRetardFilter(admin.SimpleListFilter):
    title = 'En retard'
    parameter_name = 'En_retard'
    
    def lookups(self, request, model_admin):
        return [('oui', 'Oui'), ('non', 'Non')]
    
    def queryset(self, request, queryset):
        aujourd_hui = timezone.now().date()
        if self.value() == 'oui':
            return queryset.filter(status='publiee', date_souhaitee__lt=aujourd_hui)
        if self.value() == 'non':
            return queryset.exclude(status='publiee', date_souhaitee__lt=aujourd_hui)
        return queryset
        


@admin.register(Expedition)
class ExpeditionAdmin(admin.ModelAdmin):
    list_display = ('reference', 'ville_depart', 'ville_arrivee', 'date_souhaitee', 'status')
    list_filter = ('status', EnRetardFilter)