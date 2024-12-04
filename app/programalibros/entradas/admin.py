from django.contrib import admin
from entradas.models import Entrada, cicloEscolar, detalleEntrada

# Register your models here.
admin.site.register(cicloEscolar)
admin.site.register(Entrada)
admin.site.register(detalleEntrada)