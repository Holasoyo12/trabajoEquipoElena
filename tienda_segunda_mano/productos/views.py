from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from decimal import Decimal
from .models import Producto
from .forms import ProductoForm

def catalogo(request):
    productos = Producto.objects.all()
    query = request.GET.get('q')
    categoria = request.GET.get('categoria')
    tamaño = request.GET.get('tamaño')
    colors = request.GET.getlist('color')
    precio_min = request.GET.get('precio_min')
    precio_max = request.GET.get('precio_max')

    if query:
        productos = productos.filter(Q(titulo__icontains=query) | Q(descripcion__icontains=query))
    if categoria:
        productos = productos.filter(categoria=categoria)
    if tamaño:
        productos = productos.filter(tamaño=tamaño)
    if colors:
        productos = productos.filter(color__in=colors)
    if precio_min:
        try:
            min_price = Decimal(precio_min)
            productos = productos.filter(precio__gte=min_price)
        except ValueError:
            pass
    if precio_max:
        try:
            max_price = Decimal(precio_max)
            productos = productos.filter(precio__lte=max_price)
        except ValueError:
            pass

    paginator = Paginator(productos, 12)  # 12 productos por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categorias = Producto.objects.values_list('categoria', flat=True).distinct()
    tamaños = Producto.objects.values_list('tamaño', flat=True).distinct().exclude(tamaño__isnull=True).exclude(tamaño__exact='')
    colores = Producto.objects.values_list('color', flat=True).distinct().exclude(color__isnull=True).exclude(color__exact='')

    return render(request, 'catalogo.html', {
        'productos': page_obj,
        'query': query,
        'categoria': categoria,
        'tamaño': tamaño,
        'colors': colors,
        'precio_min': precio_min,
        'precio_max': precio_max,
        'categorias': categorias,
        'tamaños': tamaños,
        'colores': colores,
    })

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    resenas = producto.vendedor.resenas_recibidas.all()[:5]  # Últimas 5 reseñas
    return render(request, 'detalle_producto.html', {
        'producto': producto,
        'resenas': resenas,
    })

@login_required
def subir_producto(request):
    if not request.user.is_superuser:
        messages.error(request, 'Solo administradores pueden subir productos.')
        return redirect('home')
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save(commit=False)
            producto.vendedor = request.user
            producto.save()
            messages.success(request, 'Producto subido exitosamente.')
            return redirect('perfil')
    else:
        form = ProductoForm()
    return render(request, 'subir_producto.html', {'form': form})

@login_required
def editar_producto(request, producto_id):
    if not request.user.is_superuser:
        messages.error(request, 'Solo administradores pueden editar productos.')
        return redirect('home')
    producto = get_object_or_404(Producto, id=producto_id, vendedor=request.user)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado exitosamente.')
            return redirect('perfil')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'subir_producto.html', {'form': form})

@login_required
def eliminar_producto(request, producto_id):
    if not request.user.is_superuser:
        messages.error(request, 'Solo administradores pueden eliminar productos.')
        return redirect('home')
    producto = get_object_or_404(Producto, id=producto_id, vendedor=request.user)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado exitosamente.')
        return redirect('perfil')
    return render(request, 'confirmar_eliminar.html', {'producto': producto})
