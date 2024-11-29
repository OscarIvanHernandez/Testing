from django import forms
from .models import Inventario


class FormInventario(forms.ModelForm):

    class Meta:
        model = Inventario
        fields = '__all__'
        error_messages = {
            'libro': {
                'required': "Debe seleccionar un libro para agregar al inventario.",
            },
            'fechaIngreso': {
                'required': "Debe proporcionar una fecha de ingreso.",
                'invalid': "Introduzca una fecha válida en el formato YYYY-MM-DD HH:MM:SS.",
            },
            'cantidad': {
                'required': "Debe especificar la cantidad de libros.",
                'min_value': "Seleccione un valor que no sea menor que 0.",
                'invalid': "Ingrese un número válido para la cantidad.",
            },
            'claveCt': {
                'required': "Debe ingresar la clave del centro de trabajo.",
                'max_length': "La clave no puede exceder los 10 caracteres.",
            },
        }

    # def clean_cantidad(self):
    #     """
    #     Ajuste al formulario permite capturar el error en el formulario
    #     antes de que ocurra en la base de datos.
    #     """
    #     cantidad = self.cleaned_data.get('cantidad')
    #     if cantidad != None and cantidad < 0:
    #         raise forms.ValidationError("Seleccione un valor que no sea menor que 0.")
    #     return cantidad
