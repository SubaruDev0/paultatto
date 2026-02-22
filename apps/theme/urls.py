"""Patrones URL de Theme."""
from django.urls import path
from .views import DynamicCSSView

app_name = 'theme'

urlpatterns = [
    path('styles.css', DynamicCSSView.as_view(), name='dynamic_css'),
]
