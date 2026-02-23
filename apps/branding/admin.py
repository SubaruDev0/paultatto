"""Admin de Branding — interfaz completa para SiteConfiguration."""
from django.contrib import admin
from django.utils.html import format_html
from .models import SiteConfiguration


@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    """Admin para el singleton SiteConfiguration."""

    fieldsets = (
        ('🏷️ Identidad', {
            'fields': ('site_name', 'tagline', 'description', 'profession', 'city'),
        }),
        ('🖼️ Imágenes', {
            'fields': ('logo', 'favicon', 'og_image'),
        }),
        ('📞 Contactoo', {
            'fields': (
                'email', 'booking_notification_email', 'phone', 'whatsapp_number', 'address',
                'map_label', 'map_embed_url',
            ),
        }),
        ('📱 Redes Sociales', {
            'fields': ('instagram_url', 'tiktok_url', 'facebook_url'),
        }),
        ('✍️ Textoos del sitio', {
            'fields': ('booking_cta_text', 'hero_title', 'hero_subtitle', 'footer_text'),
        }),
        ('🔍 SEO', {
            'fields': ('meta_keywords', 'google_analytics_id'),
            'classes': ('collapse',),
        }),
    )

    def has_add_permission(self, request):
        """Permitir solo una instancia."""
        return not SiteConfiguration.objects.exists()

    def has_delete_permission(self, request, obj=None):
        """Prevenir borrado of the singleton."""
        return False

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="height:40px;">', obj.logo.url)
        return '—'
    logo_preview.short_description = 'Logo preview'
