"""
URL configuration for projeto_frota_senai project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/usuarios/', include('usuarios.urls')),
    path('api/veiculos/', include('veiculos.urls')),
    path('api/reservas/', include('reservas.urls')),
    path('api/vistorias/', include('vistorias.urls')),
]

# Frontend agora é o app React separado (frota-senai-frontend),
# rodando em http://localhost:5173 e consumindo essa API.

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
