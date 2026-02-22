"""Admin de Theme — UI de selector de color para ThemeConfiguration."""
from django.contrib import admin
from .models import ThemeConfiguration


@admin.register(ThemeConfiguration)
class ThemeConfigurationAdmin(admin.ModelAdmin):

    fieldsets = (
        ('🎨 Colores de marca', {
            'fields': ('color_primary', 'color_secondary', 'color_accent'),
        }),
        ('🌑 Fondos', {
            'fields': ('color_bg', 'color_bg_alt', 'color_surface', 'color_surface_hover'),
        }),
        ('📝 Textoo', {
            'fields': ('color_text', 'color_text_muted', 'color_text_inverse'),
        }),
        ('🔘 Botones', {
            'fields': ('color_button', 'color_button_hover', 'color_button_text'),
        }),
        ('📐 Bordes', {
            'fields': ('color_border', 'color_border_focus'),
        }),
        ('✅ Estados', {
            'fields': ('color_success', 'color_error', 'color_warning', 'color_info'),
        }),
        ('🔤 Tipografía', {
            'fields': ('font_heading', 'font_body'),
            'description': 'Usa nombres exactos de Google Fonts.',
        }),
    )

    def has_add_permission(self, request):
        return not ThemeConfiguration.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
