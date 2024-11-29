from django.db import models
from libros.models import Libros


# Modelo que representa el inventario de libros en el sistema
class Inventario(models.Model):
    # Relación de clave foránea con el modelo Libros; si un libro se elimina, su inventario también
    libro = models.ForeignKey(
        Libros, on_delete=models.CASCADE, related_name="inventarios")
    # Fecha de ingreso del libro en el inventario
    fechaIngreso = models.DateTimeField()
    # Cantidad de unidades de ese libro en el inventario
    cantidad = models.PositiveIntegerField()
    # Código de identificación para el centro de trabajo o ubicación de inventario
    claveCt = models.CharField(max_length=10, blank=False, null=False)
    # Fecha de creación del registro de inventario (se establece automáticamente al crear)
    createdInventario = models.DateTimeField(auto_now_add=True)
    # Fecha de última actualización del registro de inventario (se actualiza automáticamente)
    updatedInventario = models.DateTimeField(auto_now=True)

    def __str__(self):
        # Representación en texto del modelo
        return f"{self.libro.tituloLibro} - {self.cantidad} unidades"
