from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django import forms

from .models import Profile


# FORM usuario (User)
class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']


# FORM perfil (AHORA SÍ conectado a la base de datos)
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio']


@login_required
def perfil(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    return render(request, 'accounts/profile.html', {
        'profile': profile
    })


@login_required
def editar_perfil(request):
    user = request.user
    profile, created = Profile.objects.get_or_create(user=user)

    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=user)
        profile_form = ProfileForm(request.POST, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('perfil')

    else:
        user_form = UserForm(instance=user)
        profile_form = ProfileForm(instance=profile)

    return render(request, 'accounts/editar_perfil.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })


def registro(request):
    from django.contrib.auth.forms import UserCreationForm
    from django.contrib.auth import login

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = UserCreationForm()

    return render(request, 'accounts/signup.html', {'form': form})