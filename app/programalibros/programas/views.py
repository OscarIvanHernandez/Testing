from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import FormPrograma
from .models import Programa

# Create your views here.


def inicio(request):
    return render(request, 'paginas/inicio.html')


def programas(request):
    listaProgramas = Programa.objects.all()
    return render(request, 'programas/index.html', {'listaProgramas': listaProgramas})


def crear(request):
    formulario = FormPrograma(request.POST or None)
    if formulario.is_valid():
        formulario.save()
        messages.success(request, 'Programa guardado exitosamente')
        return redirect('/programas/lista/')
    return render(request, 'programas/crear.html', {'formulario': formulario})


def editar(request, id):
    programa = Programa.objects.get(id=id)
    formulario = FormPrograma(request.POST or None, instance=programa)
    if formulario.is_valid():
        formulario.save()
        messages.success(request, 'Programa guardado exitosamente')
        return redirect('/programas/lista/')
    return render(request, 'programas/editar.html', {'formulario': formulario})


def eliminar(request, id):
    programa = Programa.objects.get(id=id)
    programa.delete()
    return redirect('/programas/lista/')
