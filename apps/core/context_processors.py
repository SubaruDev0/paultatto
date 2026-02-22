"""
Procesadores de contexto globales — inyectan SiteConfiguration y ThemeConfiguration
en cada plantilla Django automáticamente. No hay necesidad de pasarlos en vistas.
"""
from django.core.cache import cache


def site_config(request):
    """Inyecta el singleton SiteConfiguration en todas las plantillas como `site`."""
    from apps.branding.models import SiteConfiguration
    config = cache.get('site_config')
    if config is None:
        config = SiteConfiguration.get_solo()
        cache.set('site_config', config, 300)  # caché de 5 minutos
    return {'site': config}


def theme_config(request):
    """Inyecta el singleton ThemeConfiguration en todas las plantillas como `theme`."""
    from apps.theme.models import ThemeConfiguration
    theme = cache.get('theme_config')
    if theme is None:
        theme = ThemeConfiguration.get_solo()
        cache.set('theme_config', theme, 300)
    return {'theme': theme}
