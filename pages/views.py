from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Page



class ListaPaginas(ListView):
    model = Page
    template_name = "pages/lista.html"
    context_object_name = "pages"



class DetallePagina(DetailView):
    model = Page
    template_name = "pages/detalle.html"
    context_object_name = "page"


class CrearPagina(LoginRequiredMixin, CreateView):
    model = Page
    fields = ['titulo', 'subtitulo', 'contenido', 'imagen']
    template_name = "pages/crear.html"
    success_url = reverse_lazy('lista_paginas')



class EditarPagina(LoginRequiredMixin, UpdateView):
    model = Page
    fields = ['titulo', 'subtitulo', 'contenido', 'imagen']
    template_name = 'pages/editar.html'
    success_url = reverse_lazy('lista_paginas')



class EliminarPagina(LoginRequiredMixin, DeleteView):
    model = Page
    template_name = 'pages/eliminar.html'
    success_url = reverse_lazy('lista_paginas')