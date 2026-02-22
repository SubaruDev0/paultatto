"""Modelos de app Scheduling — horario de trabajo y lógica de disponibilidad."""
from django.db import models
from apps.core.models import TimeStampedModel


class WorkSchedule(TimeStampedModel):
    """Define horas de trabajo para cada día de la semana."""
    DAYS = [
        (0, 'Lunes'),
        (1, 'Martes'),
        (2, 'Miércoles'),
        (3, 'Jueves'),
        (4, 'Viernes'),
        (5, 'Sábado'),
        (6, 'Domingo'),
    ]
    day_of_week = models.IntegerField(choices=DAYS, unique=True, verbose_name='Día')
    start_time = models.TimeField(verbose_name='Hora de inicio')
    end_time = models.TimeField(verbose_name='Hora de cierre')
    is_active = models.BooleanField(default=True, verbose_name='Trabajando ese día')

    class Meta:
        ordering = ['day_of_week']
        verbose_name = 'Horario de trabajo'
        verbose_name_plural = 'Horarios de trabajo'

    def __str__(self):
        return f'{self.get_day_of_week_display()}: {self.start_time} – {self.end_time}'


class BlockedDate(TimeStampedModel):
    """Marca una fecha específica como no disponible (feriado, vacaciones, etc.)."""
    date = models.DateField(unique=True, verbose_name='Fecha bloqueada')
    reason = models.CharField(
        max_length=200,
        blank=True,
        default='',
        verbose_name='Motivo',
    )

    class Meta:
        ordering = ['date']
        verbose_name = 'Fecha bloqueada'
        verbose_name_plural = 'Fechas bloqueadas'

    def __str__(self):
        return f'{self.date} — {self.reason or "Sin motivo"}'
