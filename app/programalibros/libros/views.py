from django.shortcuts import render, redirect
from .forms import LibroForm
from .models import Libros

# Create your views here.

# Vista para CREAR un libro
def registrar_libro(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_libros')
    else:
        form = LibroForm()
        
    context = {'form': form}
    return render(request, 'registrar_libro.html', context)

# Vista para LISTAR todos los libros
def listar_libros(request):
    context = {'libros': Libros.objects.all()}
    return render(request, 'listar_libros.html', context)

# Vista para EDITAR un libro
def editar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            return redirect('listar_libros')

# Vista para ELIMINAR un libro
def eliminar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        libro.delete()
        return redirect('listar_libros')
