"""
App Branding — Singleton SiteConfiguration.
Todos los datos de nombre/contacto/redes viven aquí. Cámbiolo una vez → actualiza en todas partes.
"""
from django.db import models
from apps.core.models import SingletonModel


class SiteConfiguration(SingletonModel):
    """
    Singleton que contiene toda la información de marca a nivel sitio.
    Editable desde el Admin Django. Inyectado en cada plantilla vía procesador de contexto.
    """

    # -------------------------------------------------------------------------
    # Identidad
    # -------------------------------------------------------------------------
    site_name = models.CharField(
        max_length=100,
        default='Mi Sitio',
        verbose_name='Nombre del sitio',
        help_text='Aparece en el header, footer, SEO, emails y todos los textos del sitio.',
    )
    tagline = models.CharField(
        max_length=200,
        blank=True,
        default='Tu especialista de confianza',
        verbose_name='Slogan / Tagline',
    )
    description = models.TextField(
        blank=True,
        default='',
        verbose_name='Descripción (meta SEO)',
        help_text='Textoo breve para buscadores y redes sociales.',
    )
    profession = models.CharField(
        max_length=150,
        blank=True,
        default='Especialista',
        verbose_name='Profesión / Especialidad',
        help_text='Ej: Visagista, Tatuador, Estilista',
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        default='',
        verbose_name='Ciudad',
    )

    # -------------------------------------------------------------------------
    # Multimedia
    # -------------------------------------------------------------------------
    logo = models.ImageField(
        upload_to='branding/',
        blank=True,
        null=True,
        verbose_name='Logo',
    )
    favicon = models.ImageField(
        upload_to='branding/',
        blank=True,
        null=True,
        verbose_name='Favicon (32x32)',
    )
    og_image = models.ImageField(
        upload_to='branding/',
        blank=True,
        null=True,
        verbose_name='Imagen OG (para redes sociales)',
        help_text='1200x630px recomendado.',
    )

    # -------------------------------------------------------------------------
    # Contacto
    # -------------------------------------------------------------------------
    email = models.EmailField(blank=True, default='', verbose_name='Correo electrónico de contacto')
    phone = models.CharField(max_length=30, blank=True, default='', verbose_name='Teléfono')
    whatsapp_number = models.CharField(
        max_length=30,
        blank=True,
        default='',
        verbose_name='Número WhatsApp',
        help_text='Formato internacional: +56912345678',
    )
    address = models.CharField(max_length=200, blank=True, default='', verbose_name='Dirección')
    map_embed_url = models.URLField(
        blank=True,
        default='',
        verbose_name='URL mapa embebido',
        help_text='Pega la URL embebida de Google Maps para mostrar la ubicación en la landing.',
    )
    map_label = models.CharField(
        max_length=160,
        blank=True,
        default='',
        verbose_name='Etiqueta de ubicación',
        help_text='Ej: San Pedro de la Paz, Concepción',
    )
    booking_notification_email = models.EmailField(
        blank=True,
        default='',
        verbose_name='Correo de notificación de reservas',
        help_text='Si se deja vacío, se usa el correo de contacto.',
    )

    # -------------------------------------------------------------------------
    # Redes sociales
    # -------------------------------------------------------------------------
    instagram_url = models.URLField(blank=True, default='', verbose_name='Instagram URL')
    tiktok_url = models.URLField(blank=True, default='', verbose_name='TikTok URL')
    facebook_url = models.URLField(blank=True, default='', verbose_name='Facebook URL')

    # -------------------------------------------------------------------------
    # Textoos de UX y Reservas
    # -------------------------------------------------------------------------
    booking_cta_text = models.CharField(
        max_length=100,
        default='Agenda tu hora',
        verbose_name='Textoo botón de agendamiento',
    )
    hero_title = models.CharField(
        max_length=200,
        blank=True,
        default='',
        verbose_name='Título del hero (portada)',
    )
    hero_subtitle = models.CharField(
        max_length=300,
        blank=True,
        default='',
        verbose_name='Subtítulo del hero',
    )
    footer_text = models.CharField(
        max_length=200,
        blank=True,
        default='',
        verbose_name='Textoo del footer',
        help_text='Ej: © 2025 Jared Ordenes. Todos los derechos reservados.',
    )

    # -------------------------------------------------------------------------
    # SEO
    # -------------------------------------------------------------------------
    meta_keywords = models.CharField(
        max_length=500,
        blank=True,
        default='',
        verbose_name='Meta keywords',
        help_text='Separadas por coma.',
    )
    google_analytics_id = models.CharField(
        max_length=50,
        blank=True,
        default='',
        verbose_name='Google Analytics ID',
        help_text='Ej: G-XXXXXXXXXX',
    )

    class Meta:
        verbose_name = 'Configuración del sitio'
        verbose_name_plural = 'Configuración del sitio'

    def __str__(self):
        return f'Configuración — {self.site_name}'
