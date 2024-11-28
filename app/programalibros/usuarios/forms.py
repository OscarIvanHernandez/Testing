from django import forms
#
from .models import Usuario


class FormUsuario(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        strip=False,
    )
    class Meta:
        model = Usuario
        fields = (
            'username',
            'password',
            'nombreUsuario',
            'email',
            'claveCt',
            'estatusUsuario',
            'is_staff',
            'is_superuser',
            'groups'
        )

        widgets = {
            'groups': forms.CheckboxSelectMultiple(),
        }

        error_messages = {
            'username': {
                'required':
                'El campo username es requerido, favor de completarlo.',
            },
            'password': {
                'required':
                'El campo password es requerido, favor de completarlo.',
            },
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Verifica si es edición y elimina el campo de contraseña
        if self.instance and self.instance.pk:
            self.fields.pop('password')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        # Se coloca valor default a Email
        if not email:
            return 'NO TIENE'
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        if 'password' in self.cleaned_data:
            user.set_password(self.cleaned_data['password'])
        user.save()
        self.save_m2m()
        return user


class FormReestablecerPassword(forms.Form):
    nueva_password = forms.CharField(
        label="Nueva Contraseña",
        widget=forms.PasswordInput,
        strip=False,
    )
    confirmar_password = forms.CharField(
        label="Confirmar Contraseña",
        widget=forms.PasswordInput,
        strip=False,
    )

    def clean(self):
        cleaned_data = super().clean()
        nueva_password = cleaned_data.get("nueva_password")
        confirmar_password = cleaned_data.get("confirmar_password")

        if nueva_password and confirmar_password and nueva_password != confirmar_password:
            self.add_error('confirmar_password',
                           "Las contraseñas no coinciden.")

        return cleaned_data
