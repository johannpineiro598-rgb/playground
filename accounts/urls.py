from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.registro, name='signup'),
    path('profile/', views.perfil, name='perfil'),
    path('profile/edit/', views.editar_perfil, name='editar_perfil'),
]