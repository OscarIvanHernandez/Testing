from django.shortcuts import get_object_or_404, render, redirect
from .models import Inventario
from .forms import FormInventario
# Create your views here.


def agregar_libro_inventario(request):
    if request.method == 'POST':
        form = FormInventario(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_inventario')
    else:
        form = FormInventario()
    context = {'form': form}
    return render(request, 'inventario/agregar_inventario.html', context)


def listar_libros_inventario(request):
    context = {'libros': Inventario.objects.all()}
    return render(request, 'inventario/listar_inventario.html', context)


def editar_libro_inventario(request, id):
    libro = get_object_or_404(Inventario, id=id)
    if request.method == 'POST':
        form = FormInventario(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            return redirect('listar_inventario')
    else:
        form = FormInventario(instance=libro)
    context = {'form': form}
    return render(request, 'inventario/editar_libro_inventario.html', context)


def eliminar_libro_inventario(request, id):
    inventario = get_object_or_404(Inventario, id=id)
    inventario.delete()
    return redirect('listar_inventario')

# def detalle_libro(request, libro_id):
#     libro = get_object_or_404(Libro, id=libro_id)
#     # Obtener el inventario actual del libro
#     inventario = Inventario.objects.filter(libro_id=libro_id).aggregate(total_existencia=Sum('cantidad'))
#     # Calcular el total de entradas
#     total_entradas = DetallesEntrada.objects.filter(idLibro=libro_id).aggregate(total=Sum('cantidad'))
#     # Calcular el total de salidas
#     total_salidas = DetallesSalida.objects.filter(idLibro=libro_id).aggregate(total=Sum('cantidad'))
#     context = {
#         'libro': libro,
#         'inventario': inventario['total_existencia'] or 0,
#         'total_entradas': total_entradas['total'] or 0,
#         'total_salidas': total_salidas['total'] or 0,
#         'entradas': DetallesEntrada.objects.filter(idLibro=libro_id),
#         'salidas': DetallesSalida.objects.filter(idLibro=libro_id),
#     }
#     return render(request, 'inventario/detalle_libro.html', context)
