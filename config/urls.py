"""Configuración principal de URLs para Django SaaS Boilerplate."""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    # Admin de Django
    path('admin/', admin.site.urls),

    # Páginas del sitio (inicio, sobre mí, etc.)
    path('', include('apps.pages.urls')),

    # Flujo de reservas
    path('agenda/', include('apps.booking.urls')),

    # Servicios
    path('servicios/', include('apps.services.urls')),

    # Posts / Galería (públicos)
    path('galeria/', include('apps.posts.urls')),
    path('novedades/', RedirectView.as_view(pattern_name='posts:list', permanent=True)),
    path('novedades/<int:pk>/', RedirectView.as_view(pattern_name='posts:detail', permanent=True)),

    # Dashboard de administración personalizado
    path('dashboard/', include('apps.dashboard.urls')),

    # Endpoint de hoja de estilos dinámica (CSS)
    path('theme/', include('apps.theme.urls')),
]

# Servir archivos multimedia en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
