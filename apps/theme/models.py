"""
App Theme — Singleton ThemeConfiguration.
Todas las preferencias de color y fuente viven aquí. Al guardar en el Admin Django 
se regeneran las propiedades custom de CSS servidas en /theme/styles.css.
"""
from colorfield.fields import ColorField
from django.db import models
from apps.core.models import SingletonModel


class ThemeConfiguration(SingletonModel):
    """
    Singleton que controla toda la identidad visual del sitio.
    Cada color es una propiedad custom de CSS — cambiar aquí = cambiar en todas partes.
    """

    # -------------------------------------------------------------------------
    # Colores de marca
    # -------------------------------------------------------------------------
    color_primary = ColorField(
        default='#C9A96E',
        verbose_name='Color primario (brand)',
        help_text='Color principal de la marca. Se usa en botones, acentos y highlights.',
    )
    color_secondary = ColorField(
        default='#8B6B3D',
        verbose_name='Color secundario',
    )
    color_accent = ColorField(
        default='#E8C99A',
        verbose_name='Color acento (highlights suaves)',
    )

    # -------------------------------------------------------------------------
    # Fondos
    # -------------------------------------------------------------------------
    color_bg = ColorField(
        default='#0A0A0A',
        verbose_name='Fondo principal',
    )
    color_bg_alt = ColorField(
        default='#111111',
        verbose_name='Fondo alternativo (secciones)',
    )
    color_surface = ColorField(
        default='#1A1A1A',
        verbose_name='Superficie (cards, modales)',
    )
    color_surface_hover = ColorField(
        default='#222222',
        verbose_name='Superficie — estado hover',
    )

    # -------------------------------------------------------------------------
    # Texto
    # -------------------------------------------------------------------------
    color_text = ColorField(
        default='#F5F5F0',
        verbose_name='Textoo principal',
    )
    color_text_muted = ColorField(
        default='#888888',
        verbose_name='Textoo secundario / muted',
    )
    color_text_inverse = ColorField(
        default='#0A0A0A',
        verbose_name='Textoo sobre fondo claro',
    )

    # -------------------------------------------------------------------------
    # Botones
    # -------------------------------------------------------------------------
    color_button = ColorField(
        default='#C9A96E',
        verbose_name='Color botón primario',
    )
    color_button_hover = ColorField(
        default='#B8935A',
        verbose_name='Color botón hover',
    )
    color_button_text = ColorField(
        default='#0A0A0A',
        verbose_name='Textoo en botón primario',
    )

    # -------------------------------------------------------------------------
    # Bordes y Divisores
    # -------------------------------------------------------------------------
    color_border = ColorField(
        default='#2A2A2A',
        verbose_name='Color bordes',
    )
    color_border_focus = ColorField(
        default='#C9A96E',
        verbose_name='Color borde foco (inputs)',
    )

    # -------------------------------------------------------------------------
    # Colores de estado
    # -------------------------------------------------------------------------
    color_success = ColorField(default='#4CAF50', verbose_name='Color éxito')
    color_error = ColorField(default='#F44336', verbose_name='Color error')
    color_warning = ColorField(default='#FFA726', verbose_name='Color advertencia')
    color_info = ColorField(default='#29B6F6', verbose_name='Color información')

    # -------------------------------------------------------------------------
    # Tipografía
    # -------------------------------------------------------------------------
    font_heading = models.CharField(
        max_length=100,
        default='Playfair Display',
        verbose_name='Fuente para títulos (Google Fonts)',
        help_text='Nombre exacto en Google Fonts. Ej: Playfair Display, Cormorant Garamond',
    )
    font_body = models.CharField(
        max_length=100,
        default='Inter',
        verbose_name='Fuente para cuerpo (Google Fonts)',
        help_text='Nombre exacto en Google Fonts. Ej: Inter, DM Sans, Outfit',
    )

    class Meta:
        verbose_name = 'Configuración de tema / colores'
        verbose_name_plural = 'Configuración de tema / colores'

    def __str__(self):
        return f'Tema — {self.color_primary} / {self.font_heading}'

    def as_css_variables(self):
        """Devuelve un dict de nombre de propiedad CSS → valor."""
        return {
            '--color-primary': self.color_primary,
            '--color-secondary': self.color_secondary,
            '--color-accent': self.color_accent,
            '--color-bg': self.color_bg,
            '--color-bg-alt': self.color_bg_alt,
            '--color-surface': self.color_surface,
            '--color-surface-hover': self.color_surface_hover,
            '--color-text': self.color_text,
            '--color-text-muted': self.color_text_muted,
            '--color-text-inverse': self.color_text_inverse,
            '--color-button': self.color_button,
            '--color-button-hover': self.color_button_hover,
            '--color-button-text': self.color_button_text,
            '--color-border': self.color_border,
            '--color-border-focus': self.color_border_focus,
            '--color-success': self.color_success,
            '--color-error': self.color_error,
            '--color-warning': self.color_warning,
            '--color-info': self.color_info,
            '--font-heading': f"'{self.font_heading}', serif",
            '--font-body': f"'{self.font_body}', sans-serif",
        }
