from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

def inicio(request):
    categorias = Categoria.objects.all()
    productos = Producto.objects.filter(activo=True)
    return render(request, "productos/inicio.html", {"categorias": categorias, "productos": productos})

def por_categoria(request, slug):
    categoria = get_object_or_404(Categoria, slug=slug)
    categorias = Categoria.objects.all()
    productos = Producto.objects.filter(activo=True, categoria=categoria)
    return render(request, "productos/categoria.html", {"categoria": categoria, "categorias": categorias, "productos": productos})

def detalle(request, slug):
    categorias = Categoria.objects.all()
    producto = get_object_or_404(Producto, slug=slug, activo=True)
    return render(request, "productos/detalle.html", {"categorias": categorias, "producto": producto})
