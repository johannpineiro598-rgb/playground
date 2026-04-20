from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Mensaje
from .forms import MensajeForm


# 📥 Inbox (mensajes recibidos)
@login_required
def inbox(request):
    mensajes = Mensaje.objects.filter(
        destinatario=request.user
    ).order_by('-fecha')

    return render(request, 'messaging/inbox.html', {
        'mensajes': mensajes
    })


# 👥 Lista de usuarios
@login_required
def usuarios(request):
    users = User.objects.exclude(id=request.user.id)

    return render(request, 'messaging/usuarios.html', {
        'users': users
    })


# 💬 Chat entre usuarios
@login_required
def chat(request, username):
    usuario_destino = get_object_or_404(User, username=username)

    mensajes = Mensaje.objects.filter(
        remitente__in=[request.user, usuario_destino],
        destinatario__in=[request.user, usuario_destino]
    ).order_by('fecha')

    # marcar como leídos
    mensajes.filter(
        destinatario=request.user,
        leido=False
    ).update(leido=True)

    # 🔥 POST (ENVÍO DE MENSAJES)
    if request.method == 'POST':
        form = MensajeForm(request.POST)

        if form.is_valid():
            mensaje = form.save(commit=False)
            mensaje.remitente = request.user
            mensaje.destinatario = usuario_destino
            mensaje.save()

            return redirect('chat', username=usuario_destino.username)

        else:
            print(form.errors)  # 👈 DEBUG EN CONSOLA

    else:
        form = MensajeForm()

    return render(request, 'messaging/chat.html', {
        'mensajes': mensajes,
        'form': form,
        'usuario_destino': usuario_destino
    })