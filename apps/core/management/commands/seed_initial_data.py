"""
Comando para cargar datos iniciales.
Carga SiteConfiguration, ThemeConfiguration, servicios por defecto, 
y horario de trabajo. Idempotente — seguro de correr múltiples veces.

Uso:
    python manage.py seed_initial_data
"""
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Seed initial data for the site (branding, theme, services, schedule).'

    def handle(self, *args, **options):
        self.seed_site_config()
        self.seed_theme_config()
        self.seed_services()
        self.seed_schedule()
        self.stdout.write(self.style.SUCCESS(
            '\n✅ Datos iniciales cargados correctamente.\n'
            '   Puedes editarlos en Django Admin → /admin/\n'
            '   O en el Dashboard → /dashboard/\n'
        ))

    # -------------------------------------------------------------------------
    def seed_site_config(self):
        from apps.branding.models import SiteConfiguration
        config = SiteConfiguration.get_solo()
        config.site_name        = 'Jared Ordenes'
        config.tagline          = 'Primer Visagista SB en Concepción'
        config.description      = (
            'Visagista profesional en Concepción. Especialista en análisis '
            'de tipo de rostro y cortes según estructura facial. Agenda tu hora online.'
        )
        config.profession       = 'Visagista & Barbero'
        config.city             = 'Concepción'
        config.booking_cta_text = 'Agenda tu hora'
        config.hero_title       = 'Tu mejor versión comienza aquí'
        config.hero_subtitle    = (
            'Visagista profesional en Concepción. Cortes y asesorías '
            'personalizadas según tu tipo de rostro.'
        )
        config.footer_text      = '© 2026 Jared Ordenes. Todos los derechos reservados.'
        config.instagram_url    = 'https://www.instagram.com/jared.ordenes'
        config.meta_keywords    = (
            'visagista concepcion, corte de pelo, tipo de rostro, '
            'jared ordenes, visagismo SB, agenda online, barbería'
        )
        config.save()
        self.stdout.write('  → SiteConfiguration ✓')

    # -------------------------------------------------------------------------
    def seed_theme_config(self):
        from apps.theme.models import ThemeConfiguration
        theme = ThemeConfiguration.get_solo()
        theme.color_primary       = '#C9A96E'
        theme.color_secondary     = '#8B6B3D'
        theme.color_accent        = '#E8C99A'
        theme.color_bg            = '#0A0A0A'
        theme.color_bg_alt        = '#111111'
        theme.color_surface       = '#1A1A1A'
        theme.color_surface_hover = '#222222'
        theme.color_text          = '#F5F5F0'
        theme.color_text_muted    = '#888888'
        theme.color_text_inverse  = '#0A0A0A'
        theme.color_button        = '#C9A96E'
        theme.color_button_hover  = '#B8935A'
        theme.color_button_text   = '#0A0A0A'
        theme.color_border        = '#2A2A2A'
        theme.color_border_focus  = '#C9A96E'
        theme.color_success       = '#4CAF50'
        theme.color_error         = '#F44336'
        theme.color_warning       = '#FFA726'
        theme.color_info          = '#29B6F6'
        theme.font_heading        = 'Playfair Display'
        theme.font_body           = 'Inter'
        theme.save()
        self.stdout.write('  → ThemeConfiguration ✓')

    # -------------------------------------------------------------------------
    def seed_services(self):
        from apps.services.models import ServicioCategory, Servicio, ServicioPrecioFecha
        from django.utils.text import slugify
        import datetime

        # Limpiar servicios anteriores (del boilerplate genérico)
        Servicio.objects.all().delete()
        ServicioCategory.objects.all().delete()

        # Categoría principal
        cat, _ = ServicioCategory.objects.get_or_create(
            slug='visagismo',
            defaults={'name': 'Visagismo & Corte', 'icon': '✦', 'order': 1},
        )

        # ── Servicio 1: Asesoría Visagista ──────────────────────────────────
        asesoria, _ = Servicio.objects.get_or_create(
            slug='asesoria-visagista',
            defaults={
                'category': cat,
                'name': 'Asesoría Visagista',
                'description': (
                    '🔴 Sesión presencial de 90 minutos.\n\n'
                    '¿Cansado de no saber qué hacer con tu cabello?\n'
                    '¿Buscas potenciar tu atractivo?\n\n'
                    '¡Has llegado al lugar indicado! 😎\n\n'
                    'Análisis completo de tipo de rostro con recomendaciones '
                    'personalizadas de corte, estilo y cuidado capilar.'
                ),
                'duration_minutes': 90,
                'price': 50000,   # Precio base (precio más reciente)
                'order': 1,
                'is_featured': True,
                'is_active': True,
            }
        )

        # Reglas de precio por fecha para la Asesoría Visagista
        # Febrero 2026 → $45.000 | Desde Marzo 2026 → $50.000
        ServicioPrecioFecha.objects.get_or_create(
            servicio=asesoria,
            date_from=datetime.date(2026, 2, 1),
            date_to=datetime.date(2026, 2, 28),
            defaults={
                'label': 'Precio Febrero 2026',
                'price': 45000,
            }
        )
        ServicioPrecioFecha.objects.get_or_create(
            servicio=asesoria,
            date_from=datetime.date(2026, 3, 1),
            date_to=datetime.date(2026, 12, 31),
            defaults={
                'label': 'Precio Marzo 2026 en adelante',
                'price': 50000,
            }
        )

        # ── Servicio 2: Corte según tipo de rostro ──────────────────────────
        Servicio.objects.get_or_create(
            slug='corte-segun-tipo-de-rostro',
            defaults={
                'category': cat,
                'name': 'Corte según Tipo de Rostro',
                'description': (
                    'Servicio estándar de barbería — 45 minutos.\n\n'
                    'Ubicación: Joaquín Prieto 775, Concepción.\n\n'
                    'Este servicio incluye:\n'
                    '1. Identificación del tipo de rostro.\n'
                    '2. Adaptación del corte según estructura facial.\n'
                    '3. Breve asesoría inicial (aprox. 3 minutos).\n'
                    '4. Consideración de imágenes de referencia del cliente.\n\n'
                    'Este servicio NO incluye:\n'
                    '– Análisis de temperamento, cráneo o lectura facial.\n'
                    '– Estudio de perfil profundo.\n'
                    '– Dossier digital ni diagrama técnico profesional.'
                ),
                'duration_minutes': 45,
                'price': 18000,
                'order': 2,
                'is_featured': True,
                'is_active': True,
            }
        )

        self.stdout.write('  → 2 servicios de Jared ✓')
        self.stdout.write('  → Reglas de precio por fecha ✓')

    # -------------------------------------------------------------------------
    def seed_schedule(self):
        from apps.scheduling.models import WorkSchedule
        from datetime import time

        # Lunes a Sábado: 14:30 – 18:00 (horario real de Jared aprox)
        schedule_data = [
            (0, time(14, 30), time(18, 0), True),   # Lunes
            (1, time(14, 30), time(18, 0), True),   # Martes
            (2, time(14, 30), time(18, 0), True),   # Miércoles
            (3, time(14, 30), time(18, 0), True),   # Jueves
            (4, time(14, 30), time(18, 0), True),   # Viernes
            (5, time(10, 0), time(14, 0), True),    # Sábado
            (6, time(9, 0), time(17, 0), False),    # Domingo — cerrado
        ]

        for day, start, end, active in schedule_data:
            WorkSchedule.objects.update_or_create(
                day_of_week=day,
                defaults={
                    'start_time': start,
                    'end_time': end,
                    'is_active': active,
                },
            )
        self.stdout.write('  → Horario de trabajo (Lun–Sáb) ✓')
