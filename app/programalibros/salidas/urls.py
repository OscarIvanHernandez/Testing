from django.urls import path
from . import views

urlpatterns = [
     path('lista/', views.lista_salidas, name='lista_salidas'),
     path('nueva/', views.nueva_salida, name='nueva_salida'),
     path('eliminar/<int:id>', views.eliminar_salida, name='eliminar_salida'),
     path('editar/<int:id>', views.editar_salida, name='editar_salida'),
     path('agregar_libros_salida/<int:salida_id>',
         views.agregar_libros_salida, name='agregar_libros'),
     path('eliminar_detalle_salida/<int:detalle_id>/<int:salida_id>/',
         views.eliminar_detalle_salida, name='eliminar_detalle_salida'),
     path('salida/<int:salida_id>/finalizar/', views.finalizar_salida, name='finalizar_salida'),


]
