from django.test import TestCase
from inventario.forms import FormInventario
from libros.models import Libros
from programas.models import Programa


class TestInventarioForms(TestCase):
    def setUp(self):
        # Configuración de datos de prueba
        # Creacion de programa, libro y conjuntos de datos para el form
        self.programa = Programa.objects.create(
            clave_programa="PRG001",
            nombre_programa="Programa de Educación Básica",
            descripcion="Descripción del programa",
            estatus_programa="activo"
        )

        # Crear un libro asociado al programa
        self.libro = Libros.objects.create(
            claveLibro="ABC123",
            tituloLibro="Mi Primer Libro",
            programalibro=self.programa,  # Asociar al programa creado
            nivelLibro=Libros.PREESCOLAR,
            gradoLibro=Libros.PRIMERO,
            unidadesCajaLibro=24,
            dirigido=Libros.ALUMNO
        )

        self.data0 = {
            'libro': '',
            'fechaIngreso': '',
            'cantidad': '',
            'claveCt': ''
        }

        self.data1 = {
            'libro': self.libro,
            'fechaIngreso': '2024-11-12',
            'cantidad': 1,
            'claveCt': 'AB1'
        }

    # Tests para form de inventario

    def test_inventario_form_valido(self):
        form = FormInventario(self.data1)
        self.assertTrue(form.is_valid())

    def test_inventario_form_invalido(self):
        form = FormInventario(self.data0)
        self.assertFalse(form.is_valid())

    def test_inventario_form_libro_invalido_mensaje(self):
        self.data1['libro'] = ''
        form = FormInventario(self.data1)
        self.assertEqual(
            form.errors['libro'], [
                'Debe seleccionar un libro para agregar al inventario.'])

    def test_inventario_form_fechaIngreso_vacia_mensaje(self):
        self.data1['fechaIngreso'] = ''
        form = FormInventario(self.data1)
        self.assertEqual(
            form.errors['fechaIngreso'], [
                'Debe proporcionar una fecha de ingreso.'])

    def test_inventario_form_fechaIngreso_hora_invalida_mensaje(self):
        self.data1['fechaIngreso'] = '2024-11-12 -09:10'
        form = FormInventario(self.data1)
        print(form.errors['fechaIngreso'])
        self.assertEqual(
            form.errors['fechaIngreso'], [
                'Introduzca una fecha válida en el formato YYYY-MM-DD HH:MM:SS.'])

    def test_inventario_form_fechaIngreso_invalida_mensaje(self):
        self.data1['fechaIngreso'] = '12-11-2024'
        form = FormInventario(self.data1)
        print(form.errors['fechaIngreso'])
        self.assertEqual(
            form.errors['fechaIngreso'], [
                'Introduzca una fecha válida en el formato YYYY-MM-DD HH:MM:SS.'])

    def test_inventario_form_cantidad_vacia_mensaje(self):
        self.data1['cantidad'] = ''
        form = FormInventario(self.data1)
        self.assertEqual(
            form.errors['cantidad'], ['Debe especificar la cantidad de libros.'])

    def test_inventario_form_cantidad_negativa_invalida_mensaje(self):
        self.data1['cantidad'] = -1
        form = FormInventario(self.data1)
        self.assertEqual(
            form.errors['cantidad'], ['Seleccione un valor que no sea menor que 0.'])

    def test_inventario_form_cantidad_invalida_mensaje(self):
        self.data1['cantidad'] = 'A'
        form = FormInventario(self.data1)
        self.assertEqual(
            form.errors['cantidad'], ['Ingrese un número válido para la cantidad.'])

    def test_inventario_form_claveCt_vacia_mensjae(self):
        self.data1['claveCt'] = ''
        form = FormInventario(self.data1)
        self.assertEqual(
            form.errors['claveCt'], [
                'Debe ingresar la clave del centro de trabajo.'])

    def test_inventario_form_claveCt_maximo_excedido_mensjae(self):
        self.data1['claveCt'] = 'A' * 11
        form = FormInventario(self.data1)
        self.assertEqual(
            form.errors['claveCt'], [
                'La clave no puede exceder los 10 caracteres.'])
