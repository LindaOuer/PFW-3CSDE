from django.urls import path

from .views import *

app_name = "EntrepriseApp"

urlpatterns = [
    path("welcome/<str:n>/", welcome, name="welcome"),
    path("", home, name="home"),
    path("list/", entreprises_list, name="list"),
    path("details/<int:identifiant>/", entreprise_details, name="details"),
    path("delete/<int:id>/", entreprise_delete, name="delete"),
    path("listview/", EntrepriseList.as_view(), name="listview"),
    path("create/", EntrepriseCreateView.as_view(), name="create"),
    path("update/<int:identifiant>/", EntrepriseUpdateView.as_view(), name="update"),
]
