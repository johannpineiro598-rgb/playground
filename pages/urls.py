from django.urls import path
from .views import (
    ListaPaginas,
    DetallePagina,
    CrearPagina,
    EditarPagina,
    EliminarPagina
)

urlpatterns = [
   
    path('', ListaPaginas.as_view(), name='lista_paginas'),

  
    path('crear/', CrearPagina.as_view(), name='crear_pagina'),

    
    path('<int:pk>/', DetallePagina.as_view(), name='detalle_pagina'),

    
    path('<int:pk>/editar/', EditarPagina.as_view(), name='editar_pagina'),

    
    path('<int:pk>/eliminar/', EliminarPagina.as_view(), name='eliminar_pagina'),
]