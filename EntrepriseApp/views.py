from django.http import HttpResponse
from django.shortcuts import redirect, render

from .models import Entreprise
from django.views.generic import ListView

# Create your views here.
class EntrepriseList(ListView):
    model = Entreprise
    template_name = 'EntrepriseApp/list.html'
    context_object_name = "entreprises"


def entreprise_delete(request, id):
    entreprise = Entreprise.objects.get(id=id)
    if request.method == 'POST':
        entreprise.delete()
        return redirect('EntrepriseApp:list')
    return render(request, 'EntrepriseApp/delete.html', {'entreprise': entreprise})


def entreprises_list(request):
    list = Entreprise.objects.all().order_by('-created_at')
    return render(request, 'EntrepriseApp/list.html', {'entreprises': list})
    

def entreprise_details(request, identifiant):
    entreprise = Entreprise.objects.get(id=identifiant)
    return render(request, 'EntrepriseApp/details.html', {'entreprise': entreprise})

def welcome(request, n):
    # return HttpResponse(f"<h1>Welcome {name}</h1>")
    return render(request, 'EntrepriseApp/welcome.html', {'name': n})

def home(request):
    return render(request, 'EntrepriseApp/home.html')


