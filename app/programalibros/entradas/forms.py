from django import forms
from .models import Entrada, Libros, detalleEntrada


class EntradaForm(forms.ModelForm):
    class Meta:
        model = Entrada
        fields = ['numeroFactura', 'fechaEntrada',
                  'cicloEscolar', 'observaciones']
        widgets = {
            'fechaEntrada': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_numeroFactura(self):
        numero_factura = self.cleaned_data.get('numeroFactura')
        if not numero_factura:
            raise forms.ValidationError("El número de factura es obligatorio.")
        return numero_factura

    def clean_fechaEntrada(self):
        fecha = self.cleaned_data.get('fechaEntrada')
        if not fecha:
            raise forms.ValidationError("La fecha es obligatoria.")
        return fecha

    def clean_cicloEscolar(self):
        ciclo = self.cleaned_data.get('cicloEscolar')
        if not ciclo:
            raise forms.ValidationError("Selecciona un Ciclo Escolar.")
        return ciclo

    def clean_observaciones(self):
        observaciones = self.cleaned_data.get('observaciones')
        if not observaciones:
            raise forms.ValidationError("Debes escribir alguna observación")
        return observaciones


class DetalleEntradaForm(forms.ModelForm):
    class Meta:
        model = detalleEntrada
        fields = ['libro', 'cantidad']

    def __init__(self, *args, **kwargs):
        programa = kwargs.pop('programa', None)
        super().__init__(*args, **kwargs)
        if programa:
            self.fields['libro'].queryset = Libros.objects.filter(programalibro=programa)

    def clean_cantidad(self):
        cantidad = self.cleaned_data.get('cantidad')
        if cantidad is None or cantidad <= 0:
            raise forms.ValidationError(
                "La cantidad es obligatoria y tiene que ser un numero entero positivo.")
        return cantidad
