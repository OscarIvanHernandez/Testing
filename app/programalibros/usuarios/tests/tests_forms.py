from django.test import TestCase
#
from usuarios.forms import FormUsuario
#
from usuarios.models import Usuario


class TestFormUsuario(TestCase):

    def setUp(self):
        self.central_user = Usuario.objects.create_user(
            username='central',
            password='central123',
        )

        self.data = {
            'username': 'Soje',
            'password': 'soje',
            'nombreUsuario': 'sojeguimel',
            'email': 'NO TIENE',
            'claveCt': '1234567890',
            'estatusUsuario': True
        }

    def test_usuario_form_valido(self):
        form = FormUsuario(self.data)
        self.assertTrue(form.is_valid())

    def test_usuario_inactivo_con_setter(self):
        self.central_user.is_active = False
        self.central_user.save()
        self.assertFalse(self.central_user.estatusUsuario)

    def test_return_object_usuario(self):
        self.central_user.full_clean()
        self.central_user.save()
        self.assertEqual(Usuario.objects.first().username,
                         self.central_user.__str__())

    # Campos vacios invalidos
    def test_usuario_form_nombre_vacio_invalido(self):
        self.data['username'] = ''
        form = FormUsuario(self.data)
        self.assertFalse(form.is_valid())

    def test_usuario_form_password_vacio_invalido(self):
        self.data['password'] = ''
        form = FormUsuario(self.data)
        self.assertFalse(form.is_valid())

    def test_usuario_form_username_vacio_mensaje(self):
        self.data['username'] = ''
        form = FormUsuario(self.data)
        self.assertEqual(
            form.errors['username'],
            ['El campo username es requerido, favor de completarlo.'])

    def test_usuario_form_password_vacio_mensaje(self):
        self.data['password'] = None
        form = FormUsuario(self.data)
        self.assertEqual(
            form.errors['password'],
            ['This field is required.'])

    # Campos vacios validos
    def test_usuario_form_estatusUsuario_vacio_valido(self):
        self.data['estatusUsuario'] = ''
        form = FormUsuario(self.data)
        self.assertTrue(form.is_valid())

    def test_usuario_form_email_vacio_valido(self):
        self.data['email'] = ''
        form = FormUsuario(self.data)
        self.assertTrue(form.is_valid())

    def test_usuario_form_claveCT_vacio_valido(self):
        self.data['claveCT'] = None
        form = FormUsuario(self.data)
        self.assertTrue(form.is_valid())

    def test_usuario_form_email_valor_default(self):
        self.data['email'] = ''
        form = FormUsuario(self.data)
        form.is_valid()  # Necesario para que se ejecute la limpieza de datos
        self.assertEqual(form.cleaned_data.get('email'), 'NO TIENE')
