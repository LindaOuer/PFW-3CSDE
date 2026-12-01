from django.urls import path

from .views import home, welcome

urlpatterns = [
    path('welcome/<str:n>/', welcome, name="welcome"),
    path('', home, name='home'),
]