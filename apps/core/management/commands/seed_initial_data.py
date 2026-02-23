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
        from django.conf import settings
        from apps.branding.models import SiteConfiguration
        config = SiteConfiguration.get_solo()
        config.site_name        = 'Paul Ferrada Tattoo'
        config.tagline          = 'Tatuajes personalizados en San Pedro de la Paz'
        config.description      = (
            'Estudio de tatuajes en San Pedro de la Paz, Concepción. '
            'Envía tu idea, tamaño en centímetros y zona a tatuar para una evaluación personalizada.'
        )
        config.profession       = 'Tatuador'
        config.city             = 'San Pedro de la Paz'
        config.booking_cta_text = 'Solicitar reserva'
        config.hero_title       = 'Diseños con carácter y precisión'
        config.hero_subtitle    = (
            'Hola, soy Maykol. Cuéntame tu idea, referencia visual, tamaño en centímetros '
            'y zona a tatuar para darte una respuesta clara y rápida.'
        )
        config.footer_text      = '© 2026 Paul Ferrada Tattoo. Todos los derechos reservados.'
        config.phone            = '+56 9 6222 5059'
        config.whatsapp_number  = '+56962225059'
        config.address          = 'San Pedro de la Paz, Concepción, Chile'
        config.map_label        = 'San Pedro de la Paz, Concepción'
        config.map_embed_url    = 'https://www.google.com/maps?q=San+Pedro+de+la+Paz,+Concepción,+Chile&output=embed'
        config.booking_notification_email = getattr(settings, 'BOOKING_NOTIFICATION_EMAIL', '')
        config.instagram_url    = 'https://www.instagram.com/paulferradatattoo/'
        config.meta_keywords    = (
            'tatuajes en concepción, tatuador san pedro de la paz, black and grey concepción, '
            'paul ferrada tattoo, reserva tatuajes'
        )
        config.save()
        self.stdout.write('  → SiteConfiguration ✓')

    # -------------------------------------------------------------------------
    def seed_theme_config(self):
        from apps.theme.models import ThemeConfiguration
        theme = ThemeConfiguration.get_solo()
        theme.color_primary       = '#FF1F76'
        theme.color_secondary     = '#0FC8C6'
        theme.color_accent        = '#FF7CAB'
        theme.color_bg            = '#040407'
        theme.color_bg_alt        = '#0B0B12'
        theme.color_surface       = '#151520'
        theme.color_surface_hover = '#1F1F2F'
        theme.color_text          = '#F7F5FF'
        theme.color_text_muted    = '#9A97B1'
        theme.color_text_inverse  = '#0A0A0A'
        theme.color_button        = '#FF1F76'
        theme.color_button_hover  = '#E31969'
        theme.color_button_text   = '#FFFFFF'
        theme.color_border        = '#2D2A3B'
        theme.color_border_focus  = '#FF1F76'
        theme.color_success       = '#4CAF50'
        theme.color_error         = '#F44336'
        theme.color_warning       = '#FFA726'
        theme.color_info          = '#29B6F6'
        theme.font_heading        = 'Cinzel Decorative'
        theme.font_body           = 'Work Sans'
        theme.save()
        self.stdout.write('  → ThemeConfiguration ✓')

    # -------------------------------------------------------------------------
    def seed_services(self):
        from apps.services.models import ServicioCategory, Servicio

        # Limpiar servicios anteriores (del boilerplate genérico)
        Servicio.objects.all().delete()
        ServicioCategory.objects.all().delete()

        # Categoría principal
        cat, _ = ServicioCategory.objects.get_or_create(
            slug='tatuajes',
            defaults={'name': 'Tatuajes', 'icon': '🖤', 'order': 1},
        )

        # ── Servicio 1: Evaluación de idea ──────────────────────────────────
        Servicio.objects.get_or_create(
            slug='evaluacion-de-idea',
            defaults={
                'category': cat,
                'name': 'Evaluación de idea y diseño',
                'description': (
                    'Conversamos concepto, composición y viabilidad de tu tatuaje.\n'
                    'Ideal para definir estilo, tamaño en centímetros y zona corporal.'
                ),
                'duration_minutes': 40,
                'price': 0,
                'order': 1,
                'is_featured': True,
                'is_active': True,
            }
        )

        # ── Servicio 2: Sesión black & grey ─────────────────────────────────
        Servicio.objects.get_or_create(
            slug='sesion-tatuaje-black-grey',
            defaults={
                'category': cat,
                'name': 'Sesión Black & Grey',
                'description': (
                    'Trabajo orientado a contraste, volumen y detalle.\n'
                    'Perfecto para proyectos de realismo, sombras o composición artística.'
                ),
                'duration_minutes': 180,
                'price': 0,
                'order': 2,
                'is_featured': True,
                'is_active': True,
            }
        )

        # ── Servicio 3: Sesión lettering / fine line ────────────────────────
        Servicio.objects.get_or_create(
            slug='sesion-lettering-fine-line',
            defaults={
                'category': cat,
                'name': 'Sesión Lettering y Fine Line',
                'description': (
                    'Diseños de líneas finas, palabras, nombres o frases con trazo limpio.\n'
                    'Incluye preparación del stencil y ajuste del diseño antes de tatuar.'
                ),
                'duration_minutes': 150,
                'price': 0,
                'order': 3,
                'is_featured': True,
                'is_active': True,
            }
        )

        self.stdout.write('  → 3 servicios de Paul Ferrada Tattoo ✓')

    # -------------------------------------------------------------------------
    def seed_schedule(self):
        from apps.scheduling.models import WorkSchedule
        from datetime import time

        # Martes a Sabado: 11:00 – 20:00
        schedule_data = [
            (0, time(11, 0), time(19, 0), False),   # Lunes
            (1, time(11, 0), time(20, 0), True),    # Martes
            (2, time(11, 0), time(20, 0), True),    # Miercoles
            (3, time(11, 0), time(20, 0), True),    # Jueves
            (4, time(11, 0), time(20, 0), True),    # Viernes
            (5, time(11, 0), time(18, 0), True),    # Sabado
            (6, time(11, 0), time(19, 0), False),   # Domingo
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
        self.stdout.write('  → Horario de trabajo (Mar-Sab) ✓')
