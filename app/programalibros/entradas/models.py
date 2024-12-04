from django.db import models
from django.db import models

from libros.models import Libros


class cicloEscolar(models.Model):
    ciclo = models.CharField(
        max_length=20
    )

    class Meta:
        verbose_name = 'Ciclo Escolar'
        verbose_name_plural = 'Ciclos Escolares'

    def __str__(self):
        return self.ciclo


class Estatus(models.TextChoices):
    ACTIVO = 'ACTIVO', 'A'
    INACTIVO = 'INACTIVO', 'I',


class Entrada(models.Model):
    numeroFactura = models.CharField(
        max_length=30,
        blank=True,
    )

    estatus = models.CharField(
        max_length=10,
        choices=Estatus.choices,
        default=Estatus.ACTIVO,
    )

    cicloEscolar = models.ForeignKey(
        cicloEscolar,
        on_delete=models.CASCADE,
        blank=True
    )

    fechaEntrada = models.DateField('Fecha Entrada', blank=True)

    observaciones = models.TextField(
        'Observaciones',
        max_length=250,
        blank=True
    )

    class Meta:
        verbose_name = 'Entrada'
        verbose_name_plural = 'Entradas'

    def __str__(self):
        return str(self.id)

    def total_libros(self):
        return sum(detalle.cantidad for detalle in self.detalleentrada_set.all())


class detalleEntrada(models.Model):
    entrada = models.ForeignKey(
        Entrada,
        on_delete=models.CASCADE
    )

    libro = models.ForeignKey(
        Libros, on_delete=models.CASCADE,
        blank=True
    )

    cantidad = models.IntegerField(
        'Cantidad de libros',
        blank=True
    )

    class Meta:
        verbose_name = 'Detalle de Entrada'
        verbose_name_plural = 'Detalles de Entrada'

    def __str__(self):
        return str(self.id)