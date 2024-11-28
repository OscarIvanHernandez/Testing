from django.test import TestCase
from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError
from programas.models import Programa


class TestModels(TestCase):

    def test_tabla_programas_vacia(self):
        self.assertEqual(0, Programa.objects.count())

    # Test para nuevo programa

    def test_agregar_programa(self):
        programa = Programa.objects.create(
            nombre_programa='Programa de Matemáticas',
            descripcion="Programa enfocado en libros de matemáticas",
            clave_programa="MAT001",
            estatus_programa="Activo"
        )
        self.assertEqual(programa.clave_programa, 'MAT001')

    def test_nombre_programa_agregado(self):
        programa = Programa.objects.create(
            nombre_programa='Programa de Matemáticas',
            descripcion="Programa enfocado en libros de matemáticas",
            clave_programa="MAT001",
            estatus_programa="Activo"
        )
        programa2 = Programa.objects.get(id=1)
        self.assertEqual(programa.nombre_programa, programa2.nombre_programa)

# prueba en que no crea el programa si el nombre esta en blanco
    def test_nombre_programa_no_agregado(self):
        with self.assertRaises((ValidationError, IntegrityError)):
            programa = Programa.objects.create(
                nombre_programa='',
                descripcion="Programa enfocado en libros de matemáticas",
                clave_programa="MAT001",
                estatus_programa="Activo"
            )
            programa.full_clean()

    # Prueba de no crear programa si existe duplicidad en clave programa
    def test_clave_programa_unica(self):
        Programa.objects.create(
            nombre_programa="Programa de Matemáticas",
            descripcion="Programa enfocado en libros de matemáticas",
            clave_programa="MAT001",
            estatus_programa="Activo"
        )

        with self.assertRaises(IntegrityError):
            Programa.objects.create(
                nombre_programa="Programa de Ciencias",
                descripcion="Programa enfocado en libros de ciencias",
                clave_programa="MAT001",
                estatus_programa="Inactivo"
            )

        # Prueba para listar los programas

    def test_cantidad_programas(self):
        Programa.objects.create(
            nombre_programa="Programa de Ciencias",
            descripcion="Programa enfocado en libros de ciencias",
            clave_programa="CIEN001",
            estatus_programa="Inactivo"
        )
        self.assertEqual(1, Programa.objects.count())
