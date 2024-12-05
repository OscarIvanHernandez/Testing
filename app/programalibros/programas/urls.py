from django.urls import path
from . import views

urlpatterns = [
    path('inicio/', views.inicio, name='inicio'),

    path('lista/', views.programas, name='programas'),
    path('programas/crear', views.crear, name='crear'),
    path('editar/<int:id>', views.editar, name='editar'),
    path('eliminar/<int:id>', views.eliminar, name='eliminar'),
]
