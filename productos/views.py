from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

import productos
from productos.models import Categoria, Producto
from productos.forms import CategoriaForm, ProductoForm

# Create your views here.
#Productos

def lista(request):
    productos = Producto.objects.select_related('categoria')
    return render(request, 'views/listas.html', {'productos': productos})

def detalle(request, codigoentrada): #funcion para ver un solo articulo

    productoDetalle = get_object_or_404(Producto, codigo=codigoentrada)
    return render(request, 'views/detalle.html', {'producto': productoDetalle})

def crear (request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            messages.success(request, 'Producto creado exitosamente.')
            return redirect('productos:detalle', codigoentrada=producto.codigo)
        else:
            messages.error(request, 'Error al crear el producto. Por favor, corrige los errores')

    else:
        form = ProductoForm()
    return render(request, 'views/form.html', {'form': form, 'titulo': 'Nuevo producto'})

def editar (request, codigoentrada):
    productoEditar =get_object_or_404(Producto, codigo=codigoentrada)

    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=productoEditar) #Aqui estamos obteniendo la info del formulario ya lleno y lo estamos comparando con el de producto Editar
        if form.is_valid():
            producto = form.save()
            messages.success(request, 'Producto creado exitosamente.')
            return redirect('productos:detalle', codigoentrada=producto.codigo)
        else:
            messages.error(request, 'Error al crear el producto. Por favor, corrige los errores')

    else:
        form = ProductoForm(instance=productoEditar)            
    return render(request, 'views/form.html', {'form': form, 'titulo': 'Editar producto', 'producto': productoEditar})



#Categorias    

def listacategorias(request):
    categorias = Categoria.objects.all
    return render(request, 'views/categorias/listas.html', {'productos': productos})

def detalleCategoria(request, pk): #funcion para ver un solo articulo

    categoriaDetalle = get_object_or_404(Categoria, pk=pk)
    return render(request, 'views/categorias/detalle.html', {'categoria': categoriaDetalle})

def crearCategoria (request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save()
            messages.success(request, 'Categoria creado exitosamente.')
            return redirect('productos:detalleCategoria', pk=categoria.pk)
        else:
            messages.error(request, 'Error al crear la categoria. Por favor, corrige los errores')

    else:
        form = CategoriaForm()
    return render(request, 'views/categrias/form.html', {'form': form, 'titulo': 'Nueva categoria'})

def editarCategoria (request, pk):
    categoriaEditar =get_object_or_404(Categoria, pk=pk)

    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=editarCategoria) #Aqui estamos obteniendo la info del formulario ya lleno y lo estamos comparando con el de producto Editar
        if form.is_valid():
            Categoria = form.save()
            messages.success(request, 'Categoria creada exitosamente.')
            return redirect('productos:detalleCategoria', pk=Categoria.pk)
        else:
            messages.error(request, 'Error al crear la categoria. Por favor, corrige los errores')

    else:
        form = CategoriaForm(instance=editarCategoria)            
    return render(request, 'views/categorias/form.html', {'form': form, 'titulo': 'Editar categoria', 'categoria': editarCategoria})
