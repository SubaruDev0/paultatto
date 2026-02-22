"""App Pages — modelos de contenido de la página principal."""
from django.db import models
from apps.core.models import TimeStampedModel


class HeroSection(TimeStampedModel):
    """Sección Hero / portada de la página principal."""
    title = models.CharField(max_length=200, default='', verbose_name='Título principal')
    subtitle = models.CharField(max_length=400, blank=True, default='', verbose_name='Subtítulo')
    background_image = models.ImageField(
        upload_to='pages/hero/',
        blank=True,
        null=True,
        verbose_name='Imagen de fondo',
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Hero section'
        verbose_name_plural = 'Hero sections'

    def __str__(self):
        return f'Hero: {self.title[:60]}'


class AboutSection(TimeStampedModel):
    """Sección About / sobre mí."""
    title = models.CharField(max_length=200, default='¿Quién soy?', verbose_name='Título')
    content = models.TextField(verbose_name='Contenido')
    image = models.ImageField(
        upload_to='pages/about/',
        blank=True,
        null=True,
        verbose_name='Foto',
    )
    social_link_1_label = models.CharField(
        max_length=60,
        blank=True,
        default='',
        verbose_name='Etiqueta red social 1',
        help_text='Ej: Instagram',
    )
    social_link_1_url = models.URLField(blank=True, default='', verbose_name='URL red social 1')
    social_link_2_label = models.CharField(
        max_length=60,
        blank=True,
        default='',
        verbose_name='Etiqueta red social 2',
        help_text='Ej: TikTok',
    )
    social_link_2_url = models.URLField(blank=True, default='', verbose_name='URL red social 2')
    social_link_3_label = models.CharField(
        max_length=60,
        blank=True,
        default='',
        verbose_name='Etiqueta red social 3',
        help_text='Ej: YouTube',
    )
    social_link_3_url = models.URLField(blank=True, default='', verbose_name='URL red social 3')
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Sección: Sobre mí'
        verbose_name_plural = 'Sección: Sobre mí'

    def __str__(self):
        return f'About: {self.title}'


class Testimonial(TimeStampedModel):
    """Testimonio de cliente / reseña."""
    client_name = models.CharField(max_length=100, verbose_name='Nombre del cliente')
    text = models.TextField(verbose_name='Testimonio')
    rating = models.IntegerField(
        choices=[(i, f'{i} estrellas') for i in range(1, 6)],
        default=5,
        verbose_name='Calificación',
    )
    avatar = models.ImageField(
        upload_to='pages/testimonials/',
        blank=True,
        null=True,
        verbose_name='Foto (opcional)',
    )
    is_active = models.BooleanField(default=True, verbose_name='Mostrar')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Testimonio'
        verbose_name_plural = 'Testimonios'

    def __str__(self):
        return f'{self.client_name} — {"⭐" * self.rating}'


class GalleryImage(TimeStampedModel):
    """Imagen de portafolio / galería."""
    image = models.ImageField(upload_to='pages/gallery/', verbose_name='Imagen')
    caption = models.CharField(max_length=200, blank=True, default='', verbose_name='Descripción')
    order = models.PositiveIntegerField(default=0, verbose_name='Orden')
    is_active = models.BooleanField(default=True, verbose_name='Mostrar')

    class Meta:
        ordering = ['order']
        verbose_name = 'Imagen de galería'
        verbose_name_plural = 'Galería'

    def __str__(self):
        return self.caption or f'Imagen #{self.pk}'
