"""Servicios URL patterns."""
from django.urls import path
from .views import ServicioListView, ServicioDetailView

app_name = 'services'

urlpatterns = [
    path('', ServicioListView.as_view(), name='list'),
    path('<slug:slug>/', ServicioDetailView.as_view(), name='detail'),
]
