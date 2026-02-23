"""Utilidades de correo para notificaciones de reserva/cotización."""
from __future__ import annotations

import mimetypes
import os

from django.conf import settings
from django.core.mail import EmailMultiAlternatives

from apps.branding.models import SiteConfiguration


def _build_reference_image_url(request, appointment):
    if not appointment.reference_image:
        return ''
    try:
        return request.build_absolute_uri(appointment.reference_image.url)
    except Exception:  # pragma: no cover - fallback defensivo
        return appointment.reference_image.url


def send_booking_notifications(request, appointment):
    """
    Envía correos de reserva:
    - Al tatuador (correo de notificación en SiteConfiguration o email de contacto).
    - Al cliente (si dejó email).
    """
    site = SiteConfiguration.get_solo()
    artist_email = (
        site.booking_notification_email
        or site.email
        or getattr(settings, 'BOOKING_NOTIFICATION_EMAIL', '')
        or ''
    ).strip()
    client_email = (appointment.client_email or '').strip()
    from_email = settings.DEFAULT_FROM_EMAIL
    reference_image_url = _build_reference_image_url(request, appointment)

    sent_status = {'artist_sent': False, 'client_sent': False}

    date_label = appointment.date.strftime('%d-%m-%Y')
    start_time_label = appointment.start_time.strftime('%H:%M')

    if artist_email:
        artist_subject = f'Nueva solicitud de tatuaje - {site.site_name}'
        artist_body = (
            f'Se registró una nueva reserva/cotización.\n\n'
            f'Código: {appointment.confirmation_code}\n'
            f'Cliente: {appointment.client_name}\n'
            f'Teléfono: {appointment.client_phone}\n'
            f'Email: {client_email or "No informado"}\n'
            f'Servicio: {appointment.service.name}\n'
            f'Fecha: {date_label}\n'
            f'Hora: {start_time_label}\n'
            f'Tamaño: {appointment.tattoo_size_cm or "No informado"}\n'
            f'Zona: {appointment.tattoo_zone or "No informada"}\n'
            f'Idea: {appointment.tattoo_idea or "No informada"}\n'
            f'Notas: {appointment.notes or "Sin notas"}\n'
            f'Valor: Se define directamente con Maykol según evaluación.\n'
            f'Imagen de referencia: {reference_image_url or "No adjunta"}\n'
        )
        artist_message = EmailMultiAlternatives(
            subject=artist_subject,
            body=artist_body,
            from_email=from_email,
            to=[artist_email],
            reply_to=[client_email] if client_email else None,
        )

        if appointment.reference_image:
            file_name = os.path.basename(appointment.reference_image.name)
            guessed_mime = mimetypes.guess_type(file_name)[0] or 'application/octet-stream'
            appointment.reference_image.open('rb')
            artist_message.attach(file_name, appointment.reference_image.read(), guessed_mime)
            appointment.reference_image.close()

        artist_message.send(fail_silently=False)
        sent_status['artist_sent'] = True

    if client_email:
        client_subject = f'Hemos recibido tu solicitud - {site.site_name}'
        client_body = (
            f'Hola {appointment.client_name},\n\n'
            f'Recibimos tu solicitud de reserva para tatuaje.\n'
            f'Código: {appointment.confirmation_code}\n'
            f'Servicio: {appointment.service.name}\n'
            f'Fecha: {date_label}\n'
            f'Hora: {start_time_label}\n'
            f'Tamaño: {appointment.tattoo_size_cm}\n'
            f'Zona: {appointment.tattoo_zone}\n\n'
            f'El valor final se conversa directamente con Maykol según tu diseño.\n'
            f'Pronto te contactaremos para confirmar detalles.\n'
            f'Gracias por confiar en {site.site_name}.\n'
        )
        EmailMultiAlternatives(
            subject=client_subject,
            body=client_body,
            from_email=from_email,
            to=[client_email],
        ).send(fail_silently=False)
        sent_status['client_sent'] = True

    return sent_status
