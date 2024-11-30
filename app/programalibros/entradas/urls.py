from django.urls import path
from . import views

urlpatterns = [
    path('listaEntradas/', 
         views.listaEntrada, name='lista_entradas'),
    path('nueva_entrada/', 
         views.nueva_entrada, name='nueva_entrada'),
    path('seleccionar_programa/<int:entrada_id>/',
         views.seleccionar_programa, name='seleccionar_programa'),
    path('eliminar_libro_del_carrito/<int:detalle_id>/',
         views.eliminar_libro_del_carrito, name='eliminar_libro_del_carrito'),
    path('finalizar_entrada/<int:entrada_id>/',
         views.finalizar_entrada, name='finalizar_entrada'),
    path('detalle_entrada/<int:detalle_id>/',
         views.detalle_entrada, name='detalle_entrada'),
    path('borrar_entrada/<int:detalle_id>/',
         views.borrar_entrada, name='borrar_entrada'),
    path('cancelar_entrada/<int:entrada_id>/',
         views.cancelar_entrada, name='cancelar_entrada'),
]