from django.test import TestCase
from django.urls import reverse
from salidas.models import Salidas, Libros, DetallesSalida
from datetime import date


class TestViews(TestCase):

    def setUp(self):
        self.data_salida = {
            'folioSalida': '123456',
            'claveCtOrigen': '3453453',
            'claveCtDestino': '9879879',
            'fechaSalida': '12/12/2023',
            'entrega': 'Miguel',
            'recibe': 'Juan',
            'observaciones': 'Ninguna',
            'estatusSalida': 'EN PROCESO',
            'clicloEscolarSalida': '123456',
            'idUsuario': '331209',
            'createdSalida': '',
            'updatedSalida': '',
        }

    def test_lista_salidas(self):
        response = self.client.post('/salidas/lista/')
        self.assertEqual(response.status_code, 200)

    def test_nombre_url_nuevo_usuario_response(self):
        response = self.client.get(reverse('nueva_salida'))
        self.assertEqual(response.status_code, 200)

    def test_template_correcto_nueva_salida(self):
        response = self.client.get('/salidas/nueva/')
        self.assertTemplateUsed(response, 'nueva_salida.html')

    def test_agrega_salida_form(self):
        self.client.post('/salidas/nueva/', data=self.data_salida)
        self.assertEqual(Salidas.objects.all().count(), 1)

    def test_no_agrega_sin_folio_salida(self):
        self.data_salida['folioSalida'] = ''
        self.client.post('/salidas/nueva/', data=self.data_salida)
        self.assertEqual(Salidas.objects.all().count(), 0)

    def test_no_agrega_sin_clave_ct_origen(self):
        self.data_salida['claveCtOrigen'] = ''
        self.client.post('/salidas/nueva/', data=self.data_salida)
        self.assertEqual(Salidas.objects.all().count(), 0)

    def test_no_agrega_sin_clave_ct_destino(self):
        self.data_salida['claveCtDestino'] = ''
        self.client.post('/salidas/nueva/', data=self.data_salida)
        self.assertEqual(Salidas.objects.all().count(), 0)

    def test_no_agrega_sin_fecha_salida(self):
        self.data_salida['fechaSalida'] = ''
        self.client.post('/salidas/nueva/', data=self.data_salida)
        self.assertEqual(Salidas.objects.all().count(), 0)

    def test_no_agrega_sin_ciclo_escolar_salida(self):
        self.data_salida['clicloEscolarSalida'] = ''
        self.client.post('/salidas/nueva/', data=self.data_salida)
        self.assertEqual(Salidas.objects.all().count(), 0)

    def test_no_agrega_sin_id_usuario(self):
        self.data_salida['idUsuario'] = ''
        self.client.post('/salidas/nueva/', data=self.data_salida)
        self.assertEqual(Salidas.objects.all().count(), 0)

    def test_agrega_salida2_form(self):
        self.client.post('/salidas/nueva/', data=self.data_salida)
        self.assertEqual(Salidas.objects.all().count(), 1)

    def test_editar_salida_response(self):
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id = Salidas.objects.first().id
        response = self.client.get('/salidas/editar/'+str(id))
        self.assertEqual(response.status_code, 200)

    def test_template_correct_editar_salida(self):
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id = Salidas.objects.first().id
        response = self.client.get('/salidas/editar/'+str(id))
        self.assertTemplateUsed(response, 'editar_salida.html')

    def test_editar_folio_salida(self):
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id = Salidas.objects.first().id
        data = {
            'folioSalida': '999999',
            'claveCtOrigen': '3453453',
            'claveCtDestino': '9879879',
            'fechaSalida': '12/12/2023',
            'entrega': 'Miguel',
            'recibe': 'Juan',
            'observaciones': 'Ninguna',
            'estatusSalida': 'EN PROCESO',
            'clicloEscolarSalida': '123456',
            'idUsuario': '331209',
            'createdSalida': '',
            'updatedSalida': '',
        }
        self.client.post('/salidas/editar/'+str(id), data=data)
        self.assertEqual(Salidas.objects.first().folioSalida, '999999')

    def test_borrar_salida(self):
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id = Salidas.objects.first().id
        self.client.get('/salidas/eliminar/'+str(id))
        self.assertEqual(Salidas.objects.all().count(), 0)

    def test_anadir_libros_salida_response(self):
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id = Salidas.objects.first().id
        response = self.client.get('/salidas/agregar_libros_salida/'+str(id))
        self.assertEqual(response.status_code, 200)

    def test_template_correcto_anadir_libros_salida(self):
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id = Salidas.objects.first().id
        response = self.client.get('/salidas/agregar_libros_salida/'+str(id))
        self.assertTemplateUsed(response, 'agregar_libros_salida.html')

    def test_agregar_libros_salida(self):
        Libros.objects.create(
            nombre='Ciencias Naturales'
        )
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id = Salidas.objects.first().id
        id_libro = Libros.objects.first().id
        data = {
            'idLibro': str(id_libro),
            'cantidad': '12',
            'unidadesCaja': '12',
        }
        self.client.post('/salidas/agregar_libros_salida/'+str(id), data=data)
        self.assertEqual(DetallesSalida.objects.all().count(), 1)

    def test_no_agrega_2_veces_un_libro_salida(self):
        Libros.objects.create(
            nombre='Ciencias Naturales'
        )
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id = Salidas.objects.first().id
        id_libro = Libros.objects.first().id
        data = {
            'idLibro': str(id_libro),
            'cantidad': '12',
            'unidadesCaja': '12',
        }
        self.client.post('/salidas/agregar_libros_salida/'+str(id), data=data)
        self.client.post('/salidas/agregar_libros_salida/'+str(id), data=data)
        self.assertEqual(DetallesSalida.objects.all().count(), 1)

    def test_eliminar_libro_de_salida(self):
        # Agrega libro a la salida
        Libros.objects.create(
            nombre='Ciencias Naturales'
        )
        self.client.post('/salidas/nueva/', data=self.data_salida)
        id_salida = Salidas.objects.first().id
        id_libro = Libros.objects.first().id
        data = {
            'idLibro': str(id_libro),
            'cantidad': '12',
            'unidadesCaja': '12',
        }
        self.client.post('/salidas/agregar_libros_salida/' +
                         str(id_salida), data=data)
        # Proceso eliminacion
        id_detalle = DetallesSalida.objects.first().id
        self.client.get('/salidas/eliminar_detalle_salida/' +
                        str(id_detalle)+'/'+str(id_salida))
        self.assertEqual(DetallesSalida.objects.all().count(), 1)
