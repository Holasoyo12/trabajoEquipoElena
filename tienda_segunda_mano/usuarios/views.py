from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import PerfilUsuario
from .forms import PerfilUsuarioForm

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, 'Credenciales inválidas.')
        else:
            messages.error(request, 'Credenciales inválidas.')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def perfil(request):
    perfil = request.user.perfilusuario
    productos = Producto.objects.filter(vendedor=request.user) if perfil.tipo_usuario == 'vendedor' else []
    resenas = request.user.resenas_dadas.all()
    return render(request, 'perfil.html', {
        'perfil': perfil,
        'productos': productos,
        'resenas': resenas,
    })

@login_required
def editar_perfil(request):
    perfil = request.user.perfilusuario
    if request.method == 'POST':
        form = PerfilUsuarioForm(request.POST, request.FILES, instance=perfil)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil actualizado exitosamente.')
            return redirect('perfil')
    else:
        form = PerfilUsuarioForm(instance=perfil)
    return render(request, 'editar_perfil.html', {'form': form})
