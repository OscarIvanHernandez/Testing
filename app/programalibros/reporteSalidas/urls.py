from django.urls import path
from .views import ListaSalidasView

urlpatterns = [
    path('reporte/', ListaSalidasView.as_view(), name='reporteSalidas'),
]