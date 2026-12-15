from django.urls import path

from .views import (
    ExpeditionCreateView,
    ExpeditionDeleteView,
    ExpeditionDetailView,
    ExpeditionList,
    ExpeditionUpdateView,
)

app_name = "ExpeditionApp"

urlpatterns = [
    path('list/', ExpeditionList.as_view(), name='list'),
    path('details/<str:pk>/', ExpeditionDetailView.as_view(), name='details'),
    path('create/', ExpeditionCreateView.as_view(), name='create'),
    path('update/<str:pk>/', ExpeditionUpdateView.as_view(), name='update'),
    path('delete/<str:pk>/', ExpeditionDeleteView.as_view(), name='delete'),
]
