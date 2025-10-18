from django.shortcuts import render, get_object_or_404
from .models import Producto

# Create your views here.
def saludar(request):
    context = {}
    productos = Producto.objects.all()
    context['productos'] = productos
    return render (request, "home.html", context)


def detalle(request, id):
    producto = get_object_or_404(Producto, id=id)
    return render(request, "detalle.html", {"producto": producto})

def categoria(request, categoria):
    context = {}
    productos = Producto.objects.filter(categoria=categoria)
    context['productos'] = productos
    return render(request, "categoria.html", context)

