from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def welcome(request, n):
    # return HttpResponse(f"<h1>Welcome {name}</h1>")
    return render(request, 'EntrepriseApp/welcome.html', {'name': n})

def home(request):
    return render(request, 'EntrepriseApp/home.html')


