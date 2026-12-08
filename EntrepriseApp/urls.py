from django.urls import path

from .views import home, welcome, entreprises_list, entreprise_details

app_name = 'EntrepriseApp'

urlpatterns = [
    path('welcome/<str:n>/', welcome, name="welcome"),
    path('', home, name='home'),
    path('list/', entreprises_list, name='list'),
    path('details/<int:identifiant>/', entreprise_details, name='details'),
]