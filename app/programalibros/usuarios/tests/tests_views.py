from django.test import TestCase
from django.urls import reverse
#
from django.contrib.auth.hashers import check_password
from django.contrib.auth.models import Group
#
from usuarios.models import Usuario


class TestViews(TestCase):
    def setUp(self):

        self.region_user = Usuario.objects.create_user(
            username='region',
            password='region123',
        )

        self.admin_user = Usuario.objects.create_superuser(
            username='admin',
            password='admin123',
        )

        self.data_admin = {
            'username': 'adminUser',
            'password': 'admin123',
            'nombreUsuario': 'adminSoje',
            'email': 'NO TIENE',
            'claveCt': '1234567890',
            'estatusUsuario': True,
            'is_superuser': True,
        }

        self.admin_group = Group.objects.create(name="Administración de Usuarios")

    # Si se está loggeado como central no se puede obtener response
    def test_crear_usuario_not_response(self):
        self.client.login(username='region', password='region123')
        response = self.client.get(reverse('crear_usuarios'))
        self.assertEqual(response.status_code, 403)

    # Si se está loggeado como admin se puede obtener response
    def test_crear_usuario_response(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('crear_usuarios'))
        self.assertEqual(response.status_code, 200)

    def test_nombre_url_crear_usuario_response(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('crear_usuarios'))
        self.assertEqual(response.status_code, 200)

    def test_template_correcto_crear_usuario(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get('/usuarios/nuevo/')
        self.assertTemplateUsed(response, 'crear_usuarios.html')

    def test_titulo_se_encuentra_en_el_template(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('crear_usuarios'))
        titulo = '<title> Crear cuenta de usuario </title>'
        self.assertContains(response, titulo)

    # Formulario deberia de agregar
    def test_agrega_usuario_form(self):
        self.client.login(username='admin', password='admin123')
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_agrega_usuario_sin_nombreUsuario(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['nombreUsuario'] = ''
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_agrega_usuario_sin_email(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['email'] = ''
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_agrega_usuario_email_default_value(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['email'] = ''
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        nuevo_usuario = Usuario.objects.latest('id')
        self.assertEqual(nuevo_usuario.email, '')

    def test_agrega_usuario_sin_claveCt(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['claveCt'] = ''
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_agrega_usuario_sin_estatusUsuario(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['estatusUsuario'] = ''
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    # Formulario NO deberia agregar
    def test_no_agrega_usuario_sin_username(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['username'] = ''
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_no_agrega_usuario_sin_password(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['password'] = ''
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    # No agrega si se excede el límite de car.
    def test_no_agrega_con_username_exc_char(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['username'] = 'a'*46
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_no_agrega_con_pass_exc_char(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['password'] = 'a'*146
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_no_agrega_con_nombreUsuario_exc_char(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['nombreUsuario'] = 'a'*146
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_no_agrega_con_email_exc_char(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['email'] = 'a'*146
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    def test_no_agrega_con_claveCt_exc_char(self):
        self.client.login(username='admin', password='admin123')
        self.data_admin['claveCt'] = '1'*11
        self.client.post('/usuarios/nuevo/', data=self.data_admin)
        self.assertEqual(Usuario.objects.all().count(), 2)

    # View: lista_usuarios
    def test_lista_usuarios_no_permission_response(self):
        self.client.login(username='region', password='region123')
        response = self.client.get(reverse('lista_usuarios'))
        self.assertEqual(response.status_code, 402)

    def test_lista_usuarios_response(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        self.assertEqual(response.status_code, 200)

    def test_template_correcto_lista_usuarios(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get('/usuarios/lista/')
        self.assertTemplateUsed(response, 'lista_usuarios.html')


    def test_envio_datos_usuarios(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        self.assertIn('usuarios', response.context)

    def test_envio_usuario_admin_datos_usuarios(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        usuario_admin = Usuario.objects.get(username='admin')
        self.assertIn(usuario_admin, response.context['usuarios'])

    def test_envio_usuario_region_datos_usuarios(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        usuario_region = Usuario.objects.get(username='region')
        self.assertIn(usuario_region, response.context['usuarios'])

    def test_usuario_admin_en_template(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        self.assertContains(response, 'admin')

    def test_usuario_region_en_template(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        self.assertContains(response, 'region')

    def test_no_usuario_en_lista_template(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        self.assertNotContains(response, 'soje')

    def test_usuario_admin_en_template_en_td(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        response.render()
        self.assertInHTML('<td>admin</td>', response.content.decode('utf-8'))

    def test_usuario_region_en_template_en_td(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('lista_usuarios'))
        response.render()
        self.assertInHTML('<td>region</td>', response.content.decode('utf-8'))

    # Test para login
    def test_login_response(self):
        response = self.client.get('/usuarios/login/')
        self.assertEqual(response.status_code, 200)

    def test_nombre_url_login_response(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)


    def test_titulo_se_encuentra_en_el_template_login(self):
        response = self.client.get(reverse('login'))
        titulo = '<title> Inicio de sesión </title>'
        self.assertContains(response, titulo)

    def test_campo_usuario_se_encuentra_en_el_template(self):
        response = self.client.get(reverse('login'))
        formulario = '<label for="id_username">Username:</label>'
        self.assertContains(response, formulario)

    def test_campo_password_se_encuentra_en_el_template(self):
        response = self.client.get(reverse('login'))
        formulario = '<label for="id_password">Password:</label>'
        self.assertContains(response, formulario)

    def test_login_exitoso(self):
        response = self.client.post(reverse('login'), {
            'username': 'admin',
            'password': 'admin123'
        })
        self.assertRedirects(response, reverse('inicio'))
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_login_fallido(self):
        response = self.client.post(reverse('login'), {
            'username': 'admin',
            'password': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please enter a correct username and password")
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_redirige_despues_de_iniciar_sesion(self):
        data_login = {
            'username': 'region',
            'password': 'region123',
        }
        # follow = True: Para seguir todos los redireccionamientos
        response = self.client.post(
            reverse('login'), data=data_login, follow=True)
        final_url = response.request['PATH_INFO']
        self.assertEqual(final_url, reverse('inicio'))

    # Tests para logout
    def test_boton_cerrar_se_encuentra_en_el_template_base(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('crear_usuarios'))
        boton = '<button type="submit">Cerrar Sesión</button>'
        self.assertContains(response, boton)

    def test_logout_redireccion(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('logout'), follow=True)
        final_url = response.request['PATH_INFO']
        self.assertEqual(final_url, reverse('logout'))

    # Test editar
    def test_editar_usuario_response(self):
        self.client.login(username='admin', password='admin123')
        id = Usuario.objects.first().id
        response = self.client.get('/usuarios/editar/'+str(id))
        self.assertEqual(response.status_code, 200)

    def test_editar_username(self):
        self.client.login(username='admin', password='admin123')
        data = {
            'username': 'Region',
        }
        url = reverse('editar_usuarios', args=[self.region_user.id])
        response = self.client.post(url, data)
        self.assertRedirects(response, reverse('lista_usuarios'))

    def test_editar_usuario_invalido(self):
        self.client.login(username='admin', password='admin123')
        data = {
            "username": ''
        }
        url = reverse('editar_usuarios', args=[self.region_user.id])
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "El campo username es requerido, favor de completarlo.")

    def test_editar_usuario_agregar_a_grupo(self):
        self.client.login(username='admin', password='admin123')
        data = {
            'username': 'region',
            'groups': [self.admin_group.id]
        }
        url = reverse('editar_usuarios', args=[self.region_user.id])
        response = self.client.post(url, data)
        self.assertRedirects(response, reverse('lista_usuarios'))
        self.region_user.refresh_from_db()
        self.assertIn(self.admin_group, self.region_user.groups.all())

    # 302: Indica un tipo redireccionamiento
    def test_editar_usuario_no_response(self):
        self.client.login(username='region', password='region123')
        id = Usuario.objects.first().id
        response = self.client.get('/usuarios/editar/'+str(id))
        self.assertEqual(response.status_code, 404)

    def test_template_correcto_editar_usuario(self):
        self.client.login(username='admin', password='admin123')
        id = Usuario.objects.first().id
        response = self.client.get('/usuarios/editar/'+str(id))
        self.assertTemplateUsed(response, 'crear_usuarios.html')

    def test_editar_usuario_form(self):
        self.client.login(username='admin', password='admin123')
        id = Usuario.objects.first().id
        data = {
            'username': 'soje guimel',
            'password': 'hola',
        }
        self.client.post('/usuarios/editar/'+str(id), data=data)
        self.assertEqual(
            Usuario.objects.first().username, 'soje guimel')
    
    # Test para reestablecer contraseña
    def test_acceso_restablecer_password_por_superusuario(self):
            self.client.login(username='admin', password='admin123')
            url = reverse('restablecer_password', args=[self.region_user.id])
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'Restablecer Contraseña')


    def test_acceso_denegado_para_usuario_no_autorizado(self):
        self.client.login(username='region', password='region123')
        url = reverse('restablecer_password', args=[self.region_user.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 403)


    def test_restablecer_password_exitoso_por_superusuario(self):
        self.client.login(username='admin', password='admin123')
        url = reverse('restablecer_password', args=[self.region_user.id])
        nueva_password = 'nueva'
        response = self.client.post(url, {
            'nueva_password': nueva_password,
            'confirmar_password': nueva_password
        })
        self.assertRedirects(response, reverse('lista_usuarios'))
        self.region_user.refresh_from_db()
        self.assertTrue(check_password(nueva_password, self.region_user.password))

    def test_restablecer_password_con_contrasenas_no_coincidentes(self):
        self.client.login(username='admin', password='admin123')
        url = reverse('restablecer_password', args=[self.region_user.id])
        response = self.client.post(url, {
            'nueva_password': 'nuevapassword123',
            'confirmar_password': 'diferentepassword123'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Las contraseñas no coinciden.")

    # Test borrar
    def test_borrar_usuario_response(self):
        self.client.login(username='admin', password='admin123')
        id = Usuario.objects.first().id
        response = self.client.get('/usuarios/eliminar/'+str(id))
        self.assertEqual(response.status_code, 404)