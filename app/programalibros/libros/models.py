from django.db import models

from programas.models import Programa

# Create your models here.

# Modelo para los libros
class Libros(models.Model):
    # Definición de choices para el campo dirigido
    ALUMNO = 'alumno'
    MAESTRO = 'maestro'

    DIRIGIDO_CHOICES = [
        (ALUMNO, 'Alumno'),
        (MAESTRO, 'Maestro'),
    ]

    # Definición de choices para el campo nivelLibro
    NO_ASIGNADO = 'no asignado'
    PREESCOLAR = 'preescolar'
    PRIMARIA = 'primaria'
    SECUNDARIA = 'secundaria'
    TELESECUNDARIA = 'telesecundaria'
    BACHILLERATO = 'bachillerato'
    TELEBACHILLERATO = 'telebachillerato'
    BASICA = 'basica'

    NIVEL_CHOICES = [
        (NO_ASIGNADO, 'No asignado'),
        (PREESCOLAR, 'Preescolar'),
        (PRIMARIA, 'Primaria'),
        (SECUNDARIA, 'Secundaria'),
        (TELESECUNDARIA, 'Telesecundaria'),
        (BACHILLERATO, 'Bachillerato'),
        (TELEBACHILLERATO, 'Telebachillerato'),
        (BASICA, 'Básica'),
    ]

    # Definición de choices para el campo gradoLibro
    PRIMERO = 'PRIMERO'
    SEGUNDO = 'SEGUNDO'
    TERCERO = 'TERCERO'
    CUARTO = 'CUARTO'
    QUINTO = 'QUINTO'
    SEXTO = 'SEXTO'
    TODOS = 'TODOS'

    GRADO_CHOICES = [
        (PRIMERO, 'Primero'),
        (SEGUNDO, 'Segundo'),
        (TERCERO, 'Tercero'),
        (CUARTO, 'Cuarto'),
        (QUINTO, 'Quinto'),
        (SEXTO, 'Sexto'),
        (TODOS, 'Todos'),
    ]

    # Atributos de la clase Libros
    claveLibro = models.CharField(max_length=100)
    tituloLibro = models.TextField(max_length=200)
    # foreign key para la relación con el modelo Programas
    programalibro = models.ForeignKey(Programa, on_delete=models.CASCADE)
    nivelLibro = models.CharField(
        max_length=16,
        choices=NIVEL_CHOICES,
        #default=NO_ASIGNADO,
    )
    gradoLibro = models.CharField(
        max_length=10,
        choices=GRADO_CHOICES
    )
    unidadesCajaLibro = models.SmallIntegerField()
    dirigido = models.CharField(
        max_length=7,
        choices=DIRIGIDO_CHOICES
    )
    createdLibro = models.DateTimeField(auto_now_add=True)
    updatedLibro = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.tituloLibro}"