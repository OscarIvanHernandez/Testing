from django.shortcuts import render, redirect
from django.template.response import TemplateResponse
#
from django.contrib.auth import login
from django.contrib.auth.hashers import make_password
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import permission_required, login_required
#
from .models import Usuario
from .forms import FormUsuario, FormReestablecerPassword


def usuario_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("inicio")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {"form": form})


@permission_required('usuarios.change_usuario', raise_exception=True)
def editar_usuario(request, id_usuario):
    usuario = Usuario.objects.get(id=id_usuario)
    form = FormUsuario(instance=usuario)

    if request.method == 'POST':
        form = FormUsuario(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            return redirect('lista_usuarios')
    context = {
        'form': form,
        'editar': True
    }

    return render(request, 'crear_usuarios.html', context)


@permission_required('usuarios.change_usuario', raise_exception=True)
def restablecer_password(request, id_usuario):
    usuario = Usuario.objects.get(id=id_usuario)
    form = FormReestablecerPassword()

    if request.method == 'POST':
        form = FormReestablecerPassword(request.POST)
        if form.is_valid():
            nueva_password = form.cleaned_data['nueva_password']
            usuario.password = make_password(nueva_password)
            usuario.save()
            return redirect('lista_usuarios')

    context = {
        'form': form,
        'usuario': usuario
    }
    return render(request, 'restablecer_password.html', context)


@permission_required('usuarios.delete_usuario', raise_exception=True)
def eliminar_usuario(request, id_usuario):
    Usuario.objects.get(id=id_usuario).delete()
    return redirect('lista_usuarios')


@permission_required('usuarios.add_usuario', raise_exception=True)
def crear_usuario(request):
    if request.method == 'POST':
        form = FormUsuario(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_usuarios')
    else:
        form = FormUsuario()

    context = {
        'form': FormUsuario()
    }
    return render(request, 'crear_usuarios.html', context)


@permission_required('usuarios.view_usuario', raise_exception=True)
def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    context = {
        'usuarios': usuarios
    }
    return TemplateResponse(request, 'lista_usuarios.html', context)


@login_required
def principal(request):
    return render(request, 'principal.html')

@login_required
@permission_required('usuarios.view_usuario', raise_exception=True)
def usuarios_home(request):
    return render(request, 'usuariosFuncion.html')
