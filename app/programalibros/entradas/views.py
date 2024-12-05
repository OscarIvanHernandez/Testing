from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render, redirect

from inventario.models import Inventario
from entradas.forms import DetalleEntradaForm, EntradaForm
from .models import Entrada, detalleEntrada
from libros.models import Libros
from programas.models import Programa
#
from django.contrib.auth.decorators import permission_required


@permission_required('entradas.view_entrada', raise_exception=True)
def listaEntrada(request):
    entradas = Entrada.objects.filter(estatus='ACTIVO')

    context = {
        'entradas': entradas
    }

    return render(request, 'lista_entradas.html', context)

@permission_required('entradas.view_detalleentrada', raise_exception=True)
def detalle_entrada(request, detalle_id):
    detalle_entrada = get_object_or_404(Entrada, id=detalle_id)

    detalles = detalle_entrada.detalleentrada_set.all()

    context = {
        'detalle_entrada': detalle_entrada,
        'detalles': detalles
    }

    return render(request, 'detalle_entrada.html', context)

@permission_required('entradas.add_entrada', raise_exception=True)
def nueva_entrada(request):
    if request.method == 'POST':
        form = EntradaForm(request.POST)
        if form.is_valid():
            entrada = form.save(commit=False)
            entrada.save()
            return redirect('seleccionar_programa', entrada_id=entrada.id)

        else:
            return render(request, 'nueva_entrada.html', {'form': form})

    else:
        form = EntradaForm()
    return render(request, 'nueva_entrada.html', {'form': form})


def seleccionar_programa(request, entrada_id):
    entrada = get_object_or_404(Entrada, id=entrada_id)
    programas = Programa.objects.all()
    libros = []

    if request.method == 'POST':
        programa_id = request.POST.get('programa')
        if programa_id:
            programa = get_object_or_404(Programa, id=programa_id)
            libros = Libros.objects.filter(programalibro=programa)
            form = DetalleEntradaForm(request.POST, programa=programa)
            if form.is_valid():
                libro = form.cleaned_data['libro']
                cantidad = form.cleaned_data['cantidad']

                # Actualizar o crear un nuevo detalle
                detalle_existente = entrada.detalleentrada_set.filter(libro=libro).first()
                if detalle_existente:
                    detalle_existente.cantidad += cantidad
                    detalle_existente.save()
                else:
                    detalle = detalleEntrada(libro=libro, entrada=entrada, cantidad=cantidad)
                    detalle.save()

                inventario_existente = Inventario.objects.filter(libro=libro).first()
                if inventario_existente:
                    # Si el libro ya existe en el inventario, solo aumentamos la cantidad
                    inventario_existente.cantidad += cantidad
                    inventario_existente.save()
                else:
                    # Si no existe, creamos un nuevo registro de inventario
                    inventario = Inventario(libro=libro, cantidad=cantidad, fechaIngreso=entrada.fechaEntrada)
                    inventario.save()
                    
                return redirect('seleccionar_programa', entrada_id=entrada.id)
            

    # Manejo de solicitudes AJAX
    elif request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        programa_id = request.GET.get('programa_id')
        if programa_id:
            programa = get_object_or_404(Programa, id=programa_id)
            libros = Libros.objects.filter(programalibro=programa)
            libros_data = [{"id": libro.id, "titulo": libro.tituloLibro} for libro in libros]
            return JsonResponse({"libros": libros_data}, safe=False)

    context = {
        'entrada': entrada,
        'programas': programas,
        'libros': libros,
    }
    return render(request, 'seleccionar_programa.html', context)


def eliminar_libro_del_carrito(request, detalle_id):
    detalle = detalleEntrada.objects.get(id=detalle_id)
    detalle.delete()
    return redirect('seleccionar_programa', entrada_id=detalle.entrada.id)

@permission_required('entradas.add_detalleentrada', raise_exception=True)
def finalizar_entrada(request, entrada_id):
    entrada = Entrada.objects.get(id=entrada_id)

    if entrada.detalleentrada_set.exists():
        return redirect('lista_entradas')
    else:
        messages.error(
            request, "No puedes finalizar si no has agregado ninguna entrada. Por favor, llena los campos.")
        return redirect('seleccionar_programa', entrada_id=entrada.id)


@permission_required('entradas.delete_entrada', raise_exception=True)
def borrar_entrada(request, detalle_id):
    entrada = get_object_or_404(Entrada, id=detalle_id)

    if request.method == 'POST':
        entrada.estatus = 'INACTIVO'
        entrada.save()

    return redirect('lista_entradas')


def cancelar_entrada(request, entrada_id):
    entrada = Entrada.objects.get(id=entrada_id)

    if request.method == 'POST':
        entrada.estatus = 'Cancelada'
        entrada.save()

        return redirect('lista_entradas')

