from django.http import HttpResponse
from django.shortcuts import render

from .models import Entreprise


# Create your views here.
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


