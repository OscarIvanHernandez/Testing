from django.urls import path
from django.contrib.auth import views as auth_views
#
from . import views


urlpatterns = [
    # Recordatorio para borrar esta línea
    path('principal/',
         views.principal, name='principal'),
    #
    path('nuevo/',
         views.crear_usuario, name='crear_usuarios'),
    path('editar/<int:id_usuario>',
         views.editar_usuario, name='editar_usuarios'),
    path('eliminar/<int:id_usuario>',
         views.eliminar_usuario, name='eliminar_usuario'),
    path('restablecer_password/<int:id_usuario>/',
         views.restablecer_password, name='restablecer_password'),
    path('lista/',
         views.lista_usuarios, name='lista_usuarios'),
    #
    path('',
         views.usuario_login, name='login'),
    path('logout/',
         auth_views.LogoutView.as_view(), name='logout'),
     path('funcion/',
         views.usuarios_home, name='funcionusuario'),
]
