from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views


urlpatterns = [
    # HOME
    path('', TemplateView.as_view(template_name='home.html'), name='home'),

    # MENSAJES
    path('mensajes/', include('messaging.urls')),

    # ADMIN
    path('admin/', admin.site.urls),

    # PAGES
    path('pages/', include('pages.urls')),

    # ABOUT
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),

    # LOGIN
    path('accounts/login/', auth_views.LoginView.as_view(
        template_name='accounts/login.html'
    ), name='login'),

    # LOGOUT
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),

    # APP ACCOUNTS (registro, perfil, editar perfil)
    path('accounts/', include('accounts.urls')),
]

# MEDIA FILES
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)