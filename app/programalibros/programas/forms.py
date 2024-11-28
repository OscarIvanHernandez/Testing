from django import forms
from .models import Programa


class FormPrograma(forms.ModelForm):

    class Meta:
        model = Programa
        fields = '__all__'

    def clean_clave_programa(self):
        clave_programa = self.cleaned_data.get('clave_programa')
        
        if self.instance and self.instance.pk:
            
            return clave_programa
        
        if Programa.objects.filter(clave_programa=clave_programa).exists():
            raise forms.ValidationError(
                'La clave del programa ya existe. Debe ser única.'
            )
        return clave_programa