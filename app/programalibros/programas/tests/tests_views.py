from django.test import TestCase
from django.urls import reverse
from programas.models import Programa


# Create your tests here.

class TestViews(TestCase):

    def setUp(self):

        self.programa = Programa.objects.create(
            clave_programa='TEC123',
            nombre_programa='Programa de Matemáticas',
            descripcion='Curso de matemáticas básicas',
            estatus_programa='activo'
        )
        self.data = {
            'clave_programa': 'TEC789',
            'nombre_programa': 'Programa de Física Actualizado',
            'descripcion': 'Descripción del nuevo programa',
            'estatus_programa': 'activo'
        }

    def test_inicio_view(self):
        response = self.client.get(reverse('inicio'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'paginas/inicio.html')

    def test_programas_list_view(self):
        response = self.client.get(reverse('programas'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'programas/index.html')
        self.assertContains(response, 'Programa de Matemáticas')

    def test_crear_programa_view(self):
        response = self.client.post(reverse('crear'), self.data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Programa.objects.count(), 2)
        self.assertRedirects(response, '/programas/')

    def test_editar_programa_view(self):
        response = self.client.post(
            reverse('editar', args=[self.programa.id]), self.data)
        self.assertEqual(response.status_code, 302)
        self.programa.refresh_from_db()
        self.assertEqual(self.programa.nombre_programa,
                         'Programa de Física Actualizado')
        self.assertRedirects(response, '/programas/')


    def test_eliminar_programa(self):
        response = self.client.post(reverse('eliminar', args=[self.programa.id]))
        self.assertEqual(response.status_code, 302)  
        self.assertFalse(Programa.objects.filter(id=self.programa.id).exists())
