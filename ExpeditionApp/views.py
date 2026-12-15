from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import ExpeditionForm
from .models import Expedition


# Create your views here.
class ExpeditionList(ListView):
    model = Expedition
    template_name = 'ExpeditionApp/expedition_list.html'
    context_object_name = 'expeditions'


class ExpeditionDetailView(DetailView):
    model = Expedition
    template_name = 'ExpeditionApp/expedition_detail.html'
    context_object_name = 'expedition'


class ExpeditionCreateView(CreateView):
    model = Expedition
    template_name = 'ExpeditionApp/expedition_forms.html'
    form_class = ExpeditionForm
    success_url = reverse_lazy('ExpeditionApp:list')


class ExpeditionUpdateView(UpdateView):
    model = Expedition
    template_name = 'ExpeditionApp/expedition_forms.html'
    form_class = ExpeditionForm
    success_url = reverse_lazy('ExpeditionApp:list')


class ExpeditionDeleteView(DeleteView):
    model = Expedition
    template_name = 'ExpeditionApp/expedition_delete.html'
    success_url = reverse_lazy('ExpeditionApp:list')
