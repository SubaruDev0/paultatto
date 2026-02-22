"""Servicios views."""
from django.views.generic import ListView, DetailView
from .models import Servicio, ServicioCategory


class ServicioListView(ListView):
    model = Servicio
    template_name = 'services/service_list.html'
    context_object_name = 'services'
    queryset = Servicio.objects.filter(is_active=True).select_related('category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ServicioCategory.objects.all()
        return context


class ServicioDetailView(DetailView):
    model = Servicio
    template_name = 'services/service_detail.html'
    context_object_name = 'service'
    slug_field = 'slug'
