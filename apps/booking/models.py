"""Modelos de la app Booking — Appointment."""
from django.db import models
from apps.core.models import TimeStampedModel
from apps.services.models import Servicio


class Appointment(TimeStampedModel):
    """Una cita agendada que enlaza cliente y servicio a una hora concreta."""

    STATUS_CHOICES = [
        ('pending', 'Pendiente'),
        ('confirmed', 'Confirmada'),
        ('cancelled', 'Cancelada'),
        ('completed', 'Completada'),
    ]

    # Servicio
    service = models.ForeignKey(
        Servicio,
        on_delete=models.PROTECT,
        related_name='appointments',
        verbose_name='Servicio',
    )

    # Fecha y Horario
    date = models.DateField(verbose_name='Fecha')
    start_time = models.TimeField(verbose_name='Hora de inicio')
    end_time = models.TimeField(verbose_name='Hora de fin')

    # Información del cliente
    client_name = models.CharField(max_length=150, verbose_name='Nombre del cliente')
    client_phone = models.CharField(max_length=30, verbose_name='Teléfono')
    client_email = models.EmailField(blank=True, default='', verbose_name='Correo electrónico (opcional)')
    tattoo_idea = models.TextField(
        blank=True,
        default='',
        verbose_name='Idea / diseño del tatuaje',
    )
    tattoo_size_cm = models.CharField(
        max_length=80,
        blank=True,
        default='',
        verbose_name='Tamaño aproximado (centímetros)',
    )
    tattoo_zone = models.CharField(
        max_length=120,
        blank=True,
        default='',
        verbose_name='Zona del cuerpo',
    )
    reference_image = models.ImageField(
        upload_to='booking/references/',
        blank=True,
        null=True,
        verbose_name='Imagen de referencia',
    )
    notes = models.TextField(blank=True, default='', verbose_name='Notas del cliente')

    # Precio efectivo y cupón aplicado
    final_price = models.DecimalField(
        max_digits=10, decimal_places=0, default=0,
        verbose_name='Precio pagado',
        help_text='Precio luego de aplicar regla de fecha y/o cupón de descuento.',
    )
    coupon_code = models.CharField(
        max_length=30, blank=True, default='',
        verbose_name='Cupón usado',
    )
    coupon_discount = models.DecimalField(
        max_digits=10, decimal_places=0, default=0,
        verbose_name='Descuento aplicado',
    )

    # Estado
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name='Estado',
    )

    # Código de confirmación único
    confirmation_code = models.CharField(
        max_length=10,
        unique=True,
        blank=True,
        verbose_name='Código de confirmación',
    )

    class Meta:
        ordering = ['date', 'start_time']
        verbose_name = 'Cita'
        verbose_name_plural = 'Citas'

    def __str__(self):
        return f'{self.client_name} — {self.service.name} — {self.date} {self.start_time}'

    def save(self, *args, **kwargs):
        # Autogenerar código
        if not self.confirmation_code:
            import secrets
            self.confirmation_code = secrets.token_urlsafe(6).upper()[:8]
        # Autocalcular hora de término
        if self.start_time and self.service_id:
            from datetime import datetime, timedelta
            start_dt = datetime.combine(self.date, self.start_time)
            end_dt = start_dt + timedelta(minutes=self.service.duration_minutes)
            self.end_time = end_dt.time()
        super().save(*args, **kwargs)
