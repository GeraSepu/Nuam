# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistroForm

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'¡Cuenta creada para {username}! Ahora inicia sesión.')
            # Autenticar y loguear automáticamente (opcional)
            # user = authenticate(username=user.username, password=form.cleaned_data['password1'])
            # if user:
            #     login(request, user)
            return redirect('login')  # Redirige a login después de registro
    else:
        form = RegistroForm()
    return render(request, 'accounts/registro.html', {'form': form})

def mi_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Verificar si está aprobado
            if hasattr(user, 'perfil') and not user.perfil.aprobado:
                messages.error(request, 'Tu cuenta está pendiente de aprobación por un administrador.')
                return redirect('login')
            login(request, user)
            messages.success(request, '¡Inicio de sesión exitoso!')
            return redirect('home')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    return render(request, 'accounts/login.html')

@login_required  # Requiere que el usuario esté logueado para acceder a esta vista (opcional para logout)
def mi_logout(request):
    logout(request)
    messages.success(request, '¡Sesión cerrada!')
    return redirect('login')  # O a la página principal

# Vista de ejemplo para página principal (opcional)
def home(request):
    return render(request, 'home.html', {'user': request.user})