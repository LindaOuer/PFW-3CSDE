
from django.urls import path

from OffreApp.views import (
    OffreList,
    VehiculeCreateView,
    VehiculeDeleteView,
    VehiculeDetailView,
    VehiculeList,
    VehiculeUpdateView,
)

app_name = "OffreApp"


urlpatterns = [
    path('list/', OffreList.as_view(), name='list'),
    path('vehicules/', VehiculeList.as_view(), name='vehicule_list'),
    path('vehicules/details/<int:pk>/', VehiculeDetailView.as_view(), name='vehicule_details'),
    path('vehicules/create/', VehiculeCreateView.as_view(), name='vehicule_create'),
    path('vehicules/update/<int:pk>/', VehiculeUpdateView.as_view(), name='vehicule_update'),
    path('vehicules/delete/<int:pk>/', VehiculeDeleteView.as_view(), name='vehicule_delete'),
]