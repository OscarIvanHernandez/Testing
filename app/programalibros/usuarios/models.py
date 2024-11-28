from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
#
from .managers import UsuarioManager


class Usuario(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=45, unique=True)
    password = models.CharField(max_length=145)

    nombreUsuario = models.CharField(max_length=145, blank=True)
    email = models.CharField(max_length=145, blank=True)
    claveCt = models.CharField(max_length=10, blank=True)
    estatusUsuario = models.BooleanField(default=True)

    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'username'

    objects = UsuarioManager()

    def __str__(self):
        return self.username

    @property
    def is_active(self):
        return self.estatusUsuario

    @is_active.setter
    def is_active(self, value):
        self.estatusUsuario = value
