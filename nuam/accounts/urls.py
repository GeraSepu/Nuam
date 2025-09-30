# accounts/urls.py (crea este archivo)
from django.urls import path
from . import views

urlpatterns = [
    path('registro/', views.registro, name='registro'),
    path('login/', views.mi_login, name='login'),
    path('logout/', views.mi_logout, name='logout'),
    path('', views.home, name='home'),  # Página principal
]
