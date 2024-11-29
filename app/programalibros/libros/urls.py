from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('registrar_libro/', views.registrar_libro, name='registrar_libro'),
    path('listar_libros/', views.listar_libros, name='listar_libros'),
    path('editar_libro/<int:pk>/', views.editar_libro, name='editar_libro'),
    path('eliminar_libro/<int:pk>/', views.eliminar_libro, name='eliminar_libro'),
]
