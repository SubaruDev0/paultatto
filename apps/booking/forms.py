"""Formularios de Booking."""
from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    """Formulario para detalles del cliente — paso 3 del flujo de reserva."""

    class Meta:
        model = Appointment
        fields = ['client_name', 'client_phone', 'client_email', 'notes']
        widgets = {
            'client_name': forms.TextInput(attrs={
                'placeholder': 'Tu nombre completo',
                'class': 'form-input',
                'id': 'id_client_name',
            }),
            'client_phone': forms.TextInput(attrs={
                'placeholder': '+56 9 1234 5678',
                'class': 'form-input',
                'id': 'id_client_phone',
            }),
            'client_email': forms.EmailInput(attrs={
                'placeholder': 'tu@email.com (opcional)',
                'class': 'form-input',
                'id': 'id_client_email',
            }),
            'notes': forms.Textarea(attrs={
                'placeholder': '¿Algún detalle que quieras contarme? (opcional)',
                'class': 'form-input form-textarea',
                'rows': 3,
                'id': 'id_notes',
            }),
        }
        labels = {
            'client_name': 'Tu nombre',
            'client_phone': 'Teléfono de contacto',
            'client_email': 'Correo electrónico',
            'notes': 'Comentarios',
        }
