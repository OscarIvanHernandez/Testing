from django import forms
from .models import Salidas, DetallesSalida, Libros


class FormSalidas(forms.ModelForm):

    class Meta:
        model = Salidas
        fields = '__all__'
        labels = {
            'folioSalida': 'Folio de salida',
            'claveCtOrigen': 'Clave de centro de trabajo de origen',
            'claveCtDestino': 'Clave de centro de trabajo de destino',
            'fechaSalida': 'Fecha de salida',
            'entrega': "Entrega",
            'recibe': 'Recibe',
            'observaciones': 'Observaciones',
            'estatusSalida': 'Estatus de salida',
            'clicloEscolarSalida': 'Ciclo escolar de salida',
            'idUsuario': 'Usuario',

            'createdSalida': 'Fecha de creación',
            'updatedSalida': 'Fecha de modificación',
        }
        widgets = {
            'fechaSalida': forms.DateInput(attrs={'type': 'date'}),
            'createdSalida': forms.DateInput(attrs={'type': 'date'}),
            'updatedSalida': forms.DateInput(attrs={'type': 'date'}),

        }


class FormDetallesSalida(forms.ModelForm):

    class Meta:
        model = DetallesSalida
        fields = ['idLibro', 'cantidad', 'unidadesCaja']
        labels = {
            'idLibro': 'Libro',
            'cantidad': 'Cantidad',
            'unidadesCaja': 'Unidades por caja',
        }

    idLibro = forms.ModelChoiceField(
        queryset=Libros.objects.all(), label="Libro")
    cantidad = forms.IntegerField(min_value=1, label="Cantidad")
    unidadesCaja = forms.IntegerField(min_value=1, label="Unidades por caja")
