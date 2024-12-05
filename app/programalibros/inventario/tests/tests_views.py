from django.test import TestCase
from django.urls import reverse
from inventario.models import Inventario
from libros.models import Libros
from programas.models import Programa


class TestInventarioViews(TestCase):
    def setUp(self):
        # Configuración de datos de prueba
        # Creacion de programa, libro e inventario
        self.programa = Programa.objects.create(
            clave_programa="PRG001",
            nombre_programa="Programa de Educación Básica",
            descripcion="Descripción del programa",
            estatus_programa="activo"
        )

        self.libro = Libros.objects.create(
            claveLibro="ABC123",
            tituloLibro="Mi Primer Libro",
            programalibro=self.programa,  
            nivelLibro=Libros.PREESCOLAR,
            gradoLibro=Libros.PRIMERO,
            unidadesCajaLibro=24,
            dirigido=Libros.ALUMNO
        )
        self.inventario = Inventario.objects.create(
            libro=self.libro,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10,
            claveCt="CT12345"
        )

    def test_listar_inventario_vista_carga_correctamente(self):
        """
        Prueba que la vista de listado de inventario se carga correctamente con un código de estado 200.
        """
        url = reverse('listar_inventario')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        # self.assertTemplateUsed(response, 'inventario/listar_inventario.html')

    def test_crear_inventario_vista_redirecciona_en_exito(self):
        """
        Prueba que la vista de creación de inventario redirige al usuario tras una creación exitosa.
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': 5,
            'claveCt': 'CT67890'
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('listar_inventario'))
    
    def test_carga_formulario_agregar_inventario(self):
        """
        Prueba que la vista de agregar libro en inventario cargue correctamente el formulario.
        """
        url = reverse('agregar_a_inventario')
        response = self.client.get(url)
        # Verificar que la respuesta tiene un código de estado 200 (éxito)
        self.assertEqual(response.status_code, 200)
        # Verificar el template
        self.assertTemplateUsed(response, 'inventario/agregar_inventario.html')
    
    def test_agregar_inventario_muestra_error_en_datos_invalidos(self):
        """
        Prueba que la vista de agregar muestra el formulario con errores en caso de datos inválidos.
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': '',  # Falta el libro
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': -5,  # Cantidad inválida
            'claveCt': ''   # ClaveCt vacía 
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Debe seleccionar un libro para agregar al inventario.")
        self.assertContains(response, "Seleccione un valor que no sea menor que 0.")
        self.assertContains(response, "Debe ingresar la clave del centro de trabajo.")


    def test_crear_inventario_vista_muestra_error_en_datos_libro_vacio(self):
        """
        Prueba que la vista de creación de inventario muestra un error al enviar datos inválidos (libro vacio).
        """
        url = reverse('agregar_a_inventario')
        data = {
            # 'libro': self.libro.id, # Valor inválido
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': 5,
            'claveCt': 'CT67890'
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 200)  # Se espera que devuelva la página con errores
        # Mensaje de error esperado
        self.assertContains(
            response, "Debe seleccionar un libro para agregar al inventario.")

    def test_crear_inventario_vista_muestra_error_en_datos_fechaIngreso_vacia(self):
        """
        Prueba que la vista de creación de inventario muestra un error al enviar datos inválidos (fechaIngreso vacia).
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '',  # Campo vacio
            'cantidad': 5,
            'claveCt': 'CT67890'
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 200)  # Se espera que devuelva la página con errores
        # Mensaje de error esperado
        self.assertContains(
            response, "Debe proporcionar una fecha de ingreso.")

    def test_crear_inventario_vista_muestra_error_en_datos_fechaIngreso_invalida(self):
        """
        Prueba que la vista de creación de inventario muestra un error al enviar datos inválidos (fecha invalida).
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '2024-11-07 -9:10',
            'cantidad': 5,
            'claveCt': 'CT67890'
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 200)  # Se espera que devuelva la página con errores
        # Mensaje de error esperado
        self.assertContains(
            response, "Introduzca una fecha válida en el formato YYYY-MM-DD HH:MM:SS.")

    def test_crear_inventario_vista_muestra_error_en_datos_cantidad_vacia(self):
        """
        Prueba que la vista de creación de inventario muestra un error al enviar datos inválidos (cantidad vacia).
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': '',  # Valor inválido
            'claveCt': 'CT67890'
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 200)  # Se espera que devuelva la página con errores
        # Mensaje de error esperado
        self.assertContains(
            response, "Debe especificar la cantidad de libros.")

    def test_crear_inventario_vista_muestra_error_en_datos_cantidad_invalida(self):
        """
        Prueba que la vista de creación de inventario muestra un error al enviar datos inválidos (cantidad invalida).
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': 'A',  # Valor inválido
            'claveCt': 'CT67890'
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 200)  # Se espera que devuelva la página con errores
        # Mensaje de error esperado
        self.assertContains(
            response, "Ingrese un número válido para la cantidad.")

    def test_crear_inventario_vista_muestra_error_en_datos_cantidad_negativa(self):
        """
        Prueba que la vista de creación de inventario muestra un error al enviar datos inválidos (cantidad negativa).
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': -5,  # Valor inválido
            'claveCt': 'CT67890'
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 200)  # Se espera que devuelva la página con errores
        # Mensaje de error esperado
        self.assertContains(
            response, "Seleccione un valor que no sea menor que 0.")

    def test_crear_inventario_vista_muestra_error_en_datos_claveCt_vacia(self):
        """
        Prueba que la vista de creación de inventario muestra un error al enviar datos inválidos (claveCt vacia).
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': -5,  # Valor inválido
            'claveCt': ''
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 200)  # Se espera que devuelva la página con errores
        # Mensaje de error esperado
        self.assertContains(
            response, "Debe ingresar la clave del centro de trabajo.")

    def test_crear_inventario_vista_muestra_error_en_datos_claveCt_excedida(self):
        """
        Prueba que la vista de creación de inventario muestra un error al enviar datos inválidos (claveCt excedida).
        """
        url = reverse('agregar_a_inventario')
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': -5,  # Valor inválido
            'claveCt': 'A' * 11
        }
        response = self.client.post(url, data)
        # self.assertEqual(response.status_code, 200)  # Se espera que devuelva la página con errores
        # Mensaje de error esperado
        self.assertContains(
            response, "La clave no puede exceder los 10 caracteres.")

    def test_editar_libro_inventario_vista_carga_correctamente(self):
        """
        Prueba que la vista de editar un libro en inventario se carga correctamente con un código de estado 200.
        """
        url = reverse('editar_libro_inventario', args=[self.inventario.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_editar_libro_inventario_muestra_datos_correctos(self):
        """
        Prueba que la vista de editar muestra el libro en inventario correcto según su ID.
        """
        url = reverse('editar_libro_inventario', args=[self.inventario.id])
        response = self.client.get(url)
        # self.assertEqual(response.status_code, 200)
        # Validacion doblre
        # Validacion del template
        self.assertTemplateUsed(
            response, 'inventario/editar_libro_inventario.html')
        # Validar que el libro en el formulario es el libro correcto de la instancia de Inventario
        self.assertEqual(response.context['form'].instance.libro, self.libro)

    def test_redireccion_despues_de_editar_inventario_exitoso(self):
        """
        Prueba que, después de editar un libro en inventario exitosamente, se redirige a la lista de inventario.
        """
        url = reverse('editar_libro_inventario', args=[self.inventario.id])
        data = {
            'libro': self.libro.id,
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': 8,  # Cambiamos la cantidad para probar la edición
            'claveCt': 'CT67890'
        }
        response = self.client.post(url, data)
    
        # Verificar que redirige correctamente a la lista de inventario después de la edición
        self.assertRedirects(response, reverse('listar_inventario'))



    def test_editar_libro_inventario_con_id_invalido(self):
        """
        Prueba que intentar editar un libro en inventario con un ID inexistente genere un error 404.
        """
        # ID que no existe
        url = reverse('editar_libro_inventario', args=[self.inventario.id + 1])
        response = self.client.post(url)
        # Verificar que devuelve un error 404
        self.assertEqual(response.status_code, 404)
    
    def test_editar_inventario_muestra_error_en_datos_invalidos(self):
        """
        Prueba que la vista de editar muestra el formulario con errores en caso de datos inválidos.
        """
        url = reverse('editar_libro_inventario', args=[self.inventario.id])
        data = {
            'libro': '',  # Falta el libro
            'fechaIngreso': '2024-11-07 10:00:00',
            'cantidad': -5,  # Cantidad inválida
            'claveCt': ''  # Clave faltante
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Debe seleccionar un libro para agregar al inventario.")
        self.assertContains(response, "Seleccione un valor que no sea menor que 0.")
        self.assertContains(response, "Debe ingresar la clave del centro de trabajo.")


    def test_eliminar_libro_inventario(self):
        """
        Prueba que la vista de eliminación elimine el libro en inventario y redirija correctamente.
        """
        url = reverse('eliminar_libro_inventario', args=[self.inventario.id])
        self.client.post(url)
        # Confirmar que el inventario ha sido eliminado
        self.assertFalse(Inventario.objects.filter(
            id=self.inventario.id).exists())

    def test_eliminar_inventario_con_id_invalido(self):
        """
        Prueba que intentar eliminar un inventario con un ID inexistente genere un error 404.
        """
        # ID que no existe
        url = reverse('eliminar_libro_inventario',
                      args=[self.inventario.id + 1])
        response = self.client.post(url)
        # Verificar que devuelve un error 404
        self.assertEqual(response.status_code, 404)
