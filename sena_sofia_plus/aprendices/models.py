from django.db import models
from usuarios.models import Usuario


class Aprendiz(Usuario):
    programa = models.CharField(max_length=100)
    ficha = models.CharField(max_length=20)
    competencias = models.TextField()
    resultados = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.documento})"