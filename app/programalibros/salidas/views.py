from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Salidas, DetallesSalida
from inventario.models import Inventario
from .forms import FormSalidas, FormDetallesSalida


def lista_salidas(request):
    context = {'salidas': Salidas.objects.all()}
    return render(request, 'lista_salidas.html', context)


def nueva_salida(request):
    if request.method == 'POST':
        form = FormSalidas(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_salidas')
    else:
        form = FormSalidas()

    context = {'form': form}
    return render(request, 'nueva_salida.html', context)


def eliminar_salida(request, id):
    salida = Salidas.objects.get(id=id)
    salida.delete()
    return redirect('lista_salidas')


def editar_salida(request, id):
    salida = Salidas.objects.get(id=id)
    if request.method == 'POST':
        form = FormSalidas(request.POST, instance=salida)
        if form.is_valid():
            form.save()
            return redirect('lista_salidas')
    else:
        form = FormSalidas(instance=salida)
    context = {'form': form}
    return render(request, 'editar_salida.html', context)


def agregar_libros_salida(request, salida_id):
    salida = get_object_or_404(Salidas, id=salida_id)

    if request.method == 'POST':
        form = FormDetallesSalida(request.POST)
        if form.is_valid():
            libro = form.cleaned_data['idLibro']
            cantidad = form.cleaned_data['cantidad']
            detalle_existente = DetallesSalida.objects.filter(
                idSalida=salida, idLibro=libro
            ).first()

            if detalle_existente:
                # Si el detalle ya existe, sumar la cantidad
                detalle_existente.cantidad += cantidad
                detalle_existente.save()
                return redirect('agregar_libros', salida_id=salida.id)
            else:
                nuevo_detalle = form.save(commit=False)
                nuevo_detalle.idSalida = salida
                nuevo_detalle.save()
                return redirect('agregar_libros', salida_id=salida.id)
    else:
        form = FormDetallesSalida()

    detalles = DetallesSalida.objects.filter(idSalida=salida)
    return render(request, 'agregar_libros_salida.html', {
        'form': form,
        'salida': salida,
        'detalles': detalles
    })


def eliminar_detalle_salida(request, detalle_id, salida_id):
    detalle = get_object_or_404(DetallesSalida, id=detalle_id)
    detalle.delete()
    return redirect('agregar_libros', salida_id=salida_id)


def finalizar_salida(request, salida_id):
    salida = get_object_or_404(Salidas, id=salida_id)
    detalles = DetallesSalida.objects.filter(idSalida=salida)

    # Verificar que hay suficientes libros en el inventario
    for detalle in detalles:
        cantidadLibros = []
        inventarios = Inventario.objects.filter(libro=detalle.idLibro.pk)
        
        for inventario in inventarios:
            index = 0
            cantidadLibros.append(inventario.cantidad) 
        
            if cantidadLibros[index] < detalle.cantidad:
                messages.error(
                    request,
                    f"No hay suficiente inventario para el libro '{detalle.idLibro.tituloLibro}' "
                    f"(Necesario: {detalle.cantidad}, Disponible: {cantidadLibros[index]})."
                )
                return redirect('agregar_libros', salida_id=salida.id)
            index += 1
            

    # Actualizar el inventario y finalizar la salida
    for detalle in detalles:
        inventario = Inventario.objects.get(libro=detalle.idLibro)
        inventario.cantidad -= detalle.cantidad
        inventario.save()

    salida.estatusSalida = Salidas.EstatusSalida.FINALIZADO
    salida.save()

    messages.success(request, "La salida ha sido finalizada exitosamente.")
    return redirect('lista_salidas')
