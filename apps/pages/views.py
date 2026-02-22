"""Vistas de Pages."""
from apps.booking.models import Appointment
from django.views.generic import TemplateView
from apps.services.models import Servicio, ServicioCategory
from apps.posts.models import Post
from .models import HeroSection, AboutSection, GalleryImage


class LandingPageView(TemplateView):
    """Landing page principal — junta todas las secciones de contenido."""
    template_name = 'landing/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['hero'] = HeroSection.objects.filter(is_active=True).first()
        context['about'] = AboutSection.objects.filter(is_active=True).first()
        context['services'] = Servicio.objects.filter(
            is_active=True
        ).select_related('category').order_by('order')[:8]
        context['featured_services'] = Servicio.objects.filter(
            is_active=True, is_featured=True
        ).select_related('category')[:3]
        context['categories'] = ServicioCategory.objects.all()
        context['gallery'] = GalleryImage.objects.filter(is_active=True)[:12]
        # Últimos posts/noticias
        context['latest_posts'] = Post.objects.filter(is_published=True).order_by('-created_at')[:3]
        context['stats_clients'] = Appointment.objects.values('client_phone').distinct().count()
        context['stats_services'] = Servicio.objects.filter(is_active=True).count()
        context['stats_bookings'] = Appointment.objects.count()
        return context
