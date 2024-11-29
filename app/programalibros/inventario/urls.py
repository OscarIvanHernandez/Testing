from django.urls import path
from . import views

urlpatterns = [
    path('listar/', views.listar_libros_inventario, name='listar_inventario'),
    path('agregar/', views.agregar_libro_inventario, name='agregar_a_inventario'),
    path('editar-libro/<int:id>/', views.editar_libro_inventario,
         name='editar_libro_inventario'),
    path('eliminar-libro/<int:id>/', views.eliminar_libro_inventario,
         name='eliminar_libro_inventario'),
]
