from django.urls import path
from . import views

urlpatterns = [
    path('saludar/', views.saludar, name='saludo'),
    path('usuarios/', views.listar_usuarios, name='listar_usuarios')
]