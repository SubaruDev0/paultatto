"""Formularios de Booking."""
from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    """Formulario para detalles del cliente — paso 3 del flujo de reserva."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['client_email'].required = True

    class Meta:
        model = Appointment
        fields = [
            'client_name',
            'client_phone',
            'client_email',
            'tattoo_idea',
            'tattoo_size_cm',
            'tattoo_zone',
            'reference_image',
            'notes',
        ]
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
                'placeholder': 'tu@email.com',
                'class': 'form-input',
                'id': 'id_client_email',
            }),
            'tattoo_idea': forms.Textarea(attrs={
                'placeholder': 'Describe tu idea o estilo (realismo, blackwork, lettering, etc.).',
                'class': 'form-input form-textarea',
                'rows': 4,
                'id': 'id_tattoo_idea',
            }),
            'tattoo_size_cm': forms.TextInput(attrs={
                'placeholder': 'Ejemplo: 12 x 8 centímetros',
                'class': 'form-input',
                'id': 'id_tattoo_size_cm',
            }),
            'tattoo_zone': forms.TextInput(attrs={
                'placeholder': 'Ej: antebrazo, cuello, espalda',
                'class': 'form-input',
                'id': 'id_tattoo_zone',
            }),
            'reference_image': forms.ClearableFileInput(attrs={
                'class': 'form-input',
                'id': 'id_reference_image',
                'accept': 'image/*',
            }),
            'notes': forms.Textarea(attrs={
                'placeholder': 'Información adicional (alergias, disponibilidad, comentarios).',
                'class': 'form-input form-textarea',
                'rows': 3,
                'id': 'id_notes',
            }),
        }
        labels = {
            'client_name': 'Tu nombre',
            'client_phone': 'Teléfono de contacto',
            'client_email': 'Correo electrónico (para enviarte la confirmación)',
            'tattoo_idea': 'Idea o diseño',
            'tattoo_size_cm': 'Tamaño aproximado en centímetros',
            'tattoo_zone': 'Zona a tatuar',
            'reference_image': 'Imagen de referencia',
            'notes': 'Comentarios adicionales (opcional)',
        }

    def clean(self):
        cleaned_data = super().clean()
        tattoo_size_cm = (cleaned_data.get('tattoo_size_cm') or '').strip()
        tattoo_zone = (cleaned_data.get('tattoo_zone') or '').strip()
        tattoo_idea = (cleaned_data.get('tattoo_idea') or '').strip()
        reference_image = cleaned_data.get('reference_image')

        if not tattoo_size_cm:
            self.add_error('tattoo_size_cm', 'Indica el tamaño aproximado en centímetros.')

        if not tattoo_zone:
            self.add_error('tattoo_zone', 'Indica la zona donde te quieres tatuar.')

        if not tattoo_idea and not reference_image:
            error_msg = 'Debes enviar al menos una descripción o una imagen de referencia.'
            self.add_error('tattoo_idea', error_msg)
            self.add_error('reference_image', error_msg)

        return cleaned_data
