from django.urls import path
from . import views

urlpatterns = [
    path('aprendices/', views.listar_aprendices, name='listar_aprendices'),
    path('aprendices/<int:aprendiz_id>/', views.detalle_aprendiz, name='detalle_aprendiz')
]
