from django.contrib import admin # type: ignore
from django.urls import path, include # type: ignore

urlpatterns = [
    path('admin/', admin.site.urls),
    path('salidas/', include('salidas.urls')),
    path('entradas/', include('entradas.urls')),
    path('programas/', include('programas.urls')),
    path('', include('usuarios.urls')),
    path('inventario/', include('inventario.urls')),
    path('libros/', include('libros.urls')),
    path('reporte-salidas/', include('reporteSalidas.urls'))
]
