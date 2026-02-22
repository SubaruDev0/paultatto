"""Vistas de Theme — servir CSS con propiedades custom desde la base de datos."""
from django.views.generic import View
from django.http import HttpResponse
from django.core.cache import cache
from .models import ThemeConfiguration


class DynamicCSSView(View):
    """
    Renders CSS :root variables from ThemeConfiguration.
    The output is cached so it doesn't hit the DB on every request.
    Caché is invalidated when ThemeConfiguration is saved (via SingletonModel._clear_cache).
    """

    def get(self, request, *args, **kwargs):
        css = cache.get('dynamic_css')

        if css is None:
            theme = ThemeConfiguration.get_solo()
            variables = theme.as_css_variables()

            lines = [':root {']
            for prop, value in variables.items():
                lines.append(f'    {prop}: {value};')
            lines.append('}')

            # Inyectar importación de Google Fonts
            font_heading = theme.font_heading.replace(' ', '+')
            font_body = theme.font_body.replace(' ', '+')
            fonts_import = (
                f"@import url('https://fonts.googleapis.com/css2?"
                f"family={font_heading}:wght@400;500;600;700&"
                f"family={font_body}:wght@300;400;500;600&display=swap');\n\n"
            )

            css = fonts_import + '\n'.join(lines)
            cache.set('dynamic_css', css, 3600)  # caché 1 hora

        return HttpResponse(css, content_type='text/css')
