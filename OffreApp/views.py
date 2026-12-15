from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from django.urls import reverse_lazy

from OffreApp.forms import OffreForm, VehiculeForm

from .models import Offre, Vehicule


# Create your views here.
class OffreList(ListView):
    model = Offre
    template_name = 'OffreApp/offre_list.html'
    context_object_name = 'offres'
    
    
class OffreDetailView(DetailView):
    model = Offre
    template_name = 'OffreApp/offre_detail.html'
    context_object_name = 'offres'
    

class OffreCreateView(CreateView):
    model = Offre
    template_name = 'OffreApp/offre_forms.html'
    context_object_name = 'offres'
    form_class = OffreForm
    
    
class OffreUpdateView(UpdateView):
    model = Offre
    template_name = 'OffreApp/offre_forms.html'
    context_object_name = 'offres'
    form_class = OffreForm
    
    
class OffreDeleteView(DeleteView):
    model = Offre
    template_name = 'OffreApp/offre_delete.html'


# Vehicule
class VehiculeList(ListView):
    model = Vehicule
    template_name = 'OffreApp/vehicule_list.html'
    context_object_name = 'vehicules'


class VehiculeDetailView(DetailView):
    model = Vehicule
    template_name = 'OffreApp/vehicule_detail.html'
    context_object_name = 'vehicule'


class VehiculeCreateView(CreateView):
    model = Vehicule
    template_name = 'OffreApp/vehicule_forms.html'
    form_class = VehiculeForm
    success_url = reverse_lazy('OffreApp:vehicule_list')


class VehiculeUpdateView(UpdateView):
    model = Vehicule
    template_name = 'OffreApp/vehicule_forms.html'
    form_class = VehiculeForm
    success_url = reverse_lazy('OffreApp:vehicule_list')


class VehiculeDeleteView(DeleteView):
    model = Vehicule
    template_name = 'OffreApp/vehicule_delete.html'
    success_url = reverse_lazy('OffreApp:vehicule_list')
