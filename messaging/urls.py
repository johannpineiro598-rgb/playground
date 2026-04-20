from django.urls import path
from .views import inbox, chat, usuarios

urlpatterns = [
    path('', inbox, name='inbox'),
    path('usuarios/', usuarios, name='usuarios'),
    path('chat/<str:username>/', chat, name='chat'),
]