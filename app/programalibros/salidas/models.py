from django.db import models


class Salidas(models.Model):
    class EstatusSalida(models.TextChoices):
        EN_PROCESO = 'EN PROCESO', 'En Proceso'
        FINALIZADO = 'FINALIZADO', 'Finalizado'

    folioSalida = models.CharField(max_length=14)
    claveCtOrigen = models.CharField(max_length=11)
    claveCtDestino = models.CharField(max_length=10)
    fechaSalida = models.DateField()

    entrega = models.CharField(max_length=150, blank=True, null=True)
    recibe = models.CharField(max_length=100, blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)

    estatusSalida = models.CharField(
        max_length=10,
        choices=EstatusSalida.choices,
        default=EstatusSalida.EN_PROCESO
    )
    clicloEscolarSalida = models.CharField(max_length=10)
    idUsuario = models.IntegerField()

    createdSalida = models.DateField(blank=True, null=True)
    updatedSalida = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.folioSalida} - {self.estatusSalida}"


class Libros(models.Model):
    nombre = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre


class DetallesSalida(models.Model):
    idSalida = models.ForeignKey(Salidas, on_delete=models.CASCADE)
    idLibro = models.ForeignKey(Libros, on_delete=models.CASCADE)
    cantidad = models.IntegerField(blank=True, null=True)
    unidadesCaja = models.IntegerField(blank=True, null=True)
    createdDetalleSalida = models.DateField(blank=True, null=True)
    updatedDetalleSalida = models.DateField(blank=True, null=True)

    class Meta:
        unique_together = ('idSalida', 'idLibro')  # Restringe duplicados
