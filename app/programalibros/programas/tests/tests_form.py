from django.test import TestCase
from programas.forms import FormPrograma
from programas.models import Programa


class TestFormPrograma(TestCase):

    def setUp(self):
        self.programa = Programa(
            clave_programa='TEC456',
            nombre_programa='Programa de Ciencia',
            descripcion='Programación basica en lenguaje de Python',
            estatus_programa='Activo'
        )

        self.data = {
            'clave_programa': 'lkj001',
            'nombre_programa': 'Programa de Ciencia',
            'descripcion': 'Descripción de prueba',
            'estatus_programa': 'activo'
        }

    def test_programa_form_valido(self):
        form = FormPrograma(self.data)
        self.assertTrue(form.is_valid())

    def test_programa_form_nombre_vacio(self):
        self.data['nombre_programa'] = ''
        form = FormPrograma(self.data)
        self.assertFalse(form.is_valid())

    def test_programa_form_clave_vacio(self):
        self.data['clave_programa'] = ''
        form = FormPrograma(self.data)
        self.assertFalse(form.is_valid())

    def test_programa_form_clave_duplicada(self):
        Programa.objects.create(
            clave_programa='TEC123',
            nombre_programa='Programa de Matemáticas',
            descripcion='Curso de matemáticas',
            estatus_programa='activo'
        )

        self.data['clave_programa'] = 'TEC123'
        form = FormPrograma(self.data)
        self.assertFalse(form.is_valid())
        self.assertIn('clave_programa', form.errors)

    def test_programa_form_clave_longitud_excedida(self):
        self.data['clave_programa'] = 'a' * 11
        form = FormPrograma(self.data)
        self.assertFalse(form.is_valid())
        self.assertIn('clave_programa', form.errors)
