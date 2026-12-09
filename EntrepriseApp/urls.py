from django.urls import path

from .views import (
    entreprise_delete,
    entreprise_details,
    entreprises_list,
    home,
    welcome,
    EntrepriseList
)

app_name = 'EntrepriseApp'

urlpatterns = [
    path('welcome/<str:n>/', welcome, name="welcome"),
    path('', home, name='home'),
    path('list/', entreprises_list, name='list'),
    path('details/<int:identifiant>/', entreprise_details, name='details'),
    path('delete/<int:id>/', entreprise_delete, name='delete'),
    path('listview/', EntrepriseList.as_view(), name='listview'),
]