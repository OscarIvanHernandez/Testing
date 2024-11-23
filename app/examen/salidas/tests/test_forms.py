from django.test import TestCase
from salidas.models import Salidas, Libros
from salidas.forms import FormSalidas, FormDetallesSalida


class TestFormSalidas(TestCase):
    def setUp(self):
        self.salida = Salidas(
            folioSalida='999999',
            claveCtOrigen='3453453',
            claveCtDestino='9879879',
            fechaSalida='12/12/2023',
            entrega='Miguel',
            recibe='Juan',
            observaciones='Ninguna',
            estatusSalida='EN PROCESO',
            clicloEscolarSalida='123456',
            idUsuario='331209',
            createdSalida='',
            updatedSalida='',
        )

        self.data = {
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

        self.data_detalles = {
            'idSalida': '',
            'idLibro': '',
            'cantidad': '12',
            'unidadesCaja': '12',
        }

    def test_salida_form_valido(self):
        form = FormSalidas(self.data)
        self.assertTrue(form.is_valid())

    def test_salida_form_folioSalidaVacio(self):
        self.data['folioSalida'] = ''
        form = FormSalidas(self.data)
        self.assertFalse(form.is_valid())

    def test_salida_form_clave_ct_destino_vacia(self):
        self.data['claveCtDestino'] = ''
        form = FormSalidas(self.data)
        self.assertFalse(form.is_valid())

    def test_salida_form_clave_ct_origen_vacia(self):
        self.data['claveCtOrigen'] = ''
        form = FormSalidas(self.data)
        self.assertFalse(form.is_valid())

    def test_salida_form_clave_ct_origen_vacia(self):
        self.data['fechaSalida'] = ''
        form = FormSalidas(self.data)
        self.assertFalse(form.is_valid())

    def test_salida_form_estatus_salida_vacia(self):
        self.data['estatusSalida'] = ''
        form = FormSalidas(self.data)
        self.assertFalse(form.is_valid())

    def test_salida_form_ciclo_escolar_vacia(self):
        self.data['clicloEscolarSalida'] = ''
        form = FormSalidas(self.data)
        self.assertFalse(form.is_valid())

    def test_salida_form_usuario_vacia(self):
        self.data['idUsuario'] = ''
        form = FormSalidas(self.data)
        self.assertFalse(form.is_valid())

    def test_detalles_salida_form(self):
        Libros.objects.create(
            nombre='Ciencias Naturales'
        )
        self.client.post('/salidas/nueva/', data=self.data)

        self.data_detalles['idSalida'] = str(Salidas.objects.first().id)
        self.data_detalles['idLibro'] = str(Libros.objects.first().id)
        form = FormDetallesSalida(self.data_detalles)
        self.assertTrue(form.is_valid())

    def test_detalles_salida_form_sin_libro(self):
        self.client.post('/salidas/nueva/', data=self.data)

        self.data_detalles['idSalida'] = str(Salidas.objects.first().id)
        form = FormDetallesSalida(self.data_detalles)
        self.assertFalse(form.is_valid())
