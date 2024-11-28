from django.db import models  # type: ignore

# Create your models here.


class Programa(models.Model):
    id = models.AutoField(primary_key=True)
    clave_programa = models.CharField(
        max_length=10, unique=True, verbose_name='clave', blank=False, null=False)
    nombre_programa = models.CharField(max_length=150, verbose_name='Nombre')
    descripcion = models.TextField(
        blank=True, null=True, verbose_name='Descripción')
    ESTATUS_CHOICES = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
    ]
    estatus_programa = models.CharField(
        max_length=8, choices=ESTATUS_CHOICES, default='activo',)

    def __str__(self):
        return self.nombre_programa
