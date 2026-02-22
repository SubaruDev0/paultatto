"""
Motor de disponibilidad — calcula ranuras de tiempo para fecha/servicio.
Esta es la lógica central usada en el flujo de reservas.
"""
from datetime import datetime, timedelta, date as date_type
from django.utils import timezone
from .models import WorkSchedule, BlockedDate


def get_available_slots(target_date: date_type, service):
    """
    Devuelve una lista de horas de inicio (objetos time) para reservas
    en una fecha dada, para un servicio con cierta duración.

    Algoritmo:
    1. Verifica si target_date está en BlockedDate -> retorna []
    2. Obtiene WorkSchedule -> retorna [] si no está activo
    3. Genera posibles horarios (start_time + intevalos)
    4. Resta horarios ya reservados
    5. Excluye horarios pasados (si es hoy)
    """
    from apps.booking.models import Appointment

    # 1. Verificar fechas bloqueadas
    if BlockedDate.objects.filter(date=target_date).exists():
        return []

    # 2. Obtener horario de trabajo
    weekday = target_date.weekday()  # Lunes=0, Domingo=6
    try:
        schedule = WorkSchedule.objects.get(day_of_week=weekday, is_active=True)
    except WorkSchedule.DoesNotExist:
        return []

    duration = timedelta(minutes=service.duration_minutes)
    slot_start = datetime.combine(target_date, schedule.start_time)
    end_of_day = datetime.combine(target_date, schedule.end_time)

    # 3. Generar horarios posibles
    all_slots = []
    while slot_start + duration <= end_of_day:
        all_slots.append(slot_start.time())
        slot_start += timedelta(minutes=30)  # Granularidad de 30 min

    # 4. Obtener horarios reservados para esta fecha
    booked = Appointment.objects.filter(
        date=target_date,
        status__in=['pending', 'confirmed'],
    ).values_list('start_time', 'end_time')

    available = []
    for slot_time in all_slots:
        slot_dt = datetime.combine(target_date, slot_time)
        slot_end = slot_dt + duration

        # Comprobar superposición con cita existente
        overlaps = False
        for booked_start, booked_end in booked:
            booked_start_dt = datetime.combine(target_date, booked_start)
            booked_end_dt = datetime.combine(target_date, booked_end)
            if slot_dt < booked_end_dt and slot_end > booked_start_dt:
                overlaps = True
                break

        if not overlaps:
            # 5. Excluir horarios pasados (si es hoy)
            if target_date == date_type.today():
                now = timezone.localtime(timezone.now()).time()
                if slot_time <= now:
                    continue
            available.append(slot_time)

    return available
