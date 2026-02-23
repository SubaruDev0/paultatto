"""Vistas de Booking — flujo de reservas de varios pasos."""
import json
import logging
from datetime import date, date as date_type, time as time_type, timedelta

from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import TemplateView

from apps.scheduling.utils import get_available_slots
from apps.services.models import Coupon, Servicio

from .emails import send_booking_notifications
from .forms import AppointmentForm
from .models import Appointment

logger = logging.getLogger(__name__)


class BookingStepOneView(TemplateView):
    """Paso 1 — Seleccionar servicio."""
    template_name = 'booking/step1_service.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['services'] = Servicio.objects.filter(is_active=True).select_related('category')
        return context


class BookingStepTwoView(TemplateView):
    """Paso 2 — Seleccionar fecha en el calendario."""
    template_name = 'booking/step2_date.html'

    def get(self, request, service_slug, *args, **kwargs):
        service = get_object_or_404(Servicio, slug=service_slug, is_active=True)
        requested_date = request.GET.get('date', '').strip()
        today = date.today()
        available_dates = []

        for i in range(1, 31):
            target_date = today + timedelta(days=i)
            slots = get_available_slots(target_date, service)
            if slots:
                available_dates.append(target_date.isoformat())

        selected_date = requested_date if requested_date in available_dates else ''
        if not selected_date and available_dates:
            selected_date = available_dates[0]

        return self.render_to_response({
            'service': service,
            'available_dates_json': json.dumps(available_dates),
            'initial_selected_date': selected_date,
        })


class BookingGetSlotsView(View):
    """AJAX — Devuelve horarios disponibles para fecha y servicio dados."""

    def get(self, request, *args, **kwargs):
        service_slug = request.GET.get('service')
        target_date_str = request.GET.get('date')

        if not service_slug or not target_date_str:
            return JsonResponse({'error': 'Faltan parámetros'}, status=400)

        try:
            target_date = date_type.fromisoformat(target_date_str)
            service = get_object_or_404(Servicio, slug=service_slug, is_active=True)
            slots = get_available_slots(target_date, service)
            return JsonResponse({
                'slots': [slot.strftime('%H:%M') for slot in slots],
                'price_for_date': int(service.get_price_for_date(target_date)),
            })
        except Exception as exc:  # pragma: no cover - fallback defensivo
            return JsonResponse({'error': str(exc)}, status=400)


class BookingValidateCouponView(View):
    """AJAX — Valida un cupón de descuento y devuelve el precio final."""

    def get(self, request, *args, **kwargs):
        code = request.GET.get('code', '').strip().upper()
        service_slug = request.GET.get('service')
        date_str = request.GET.get('date')

        if not code or not service_slug:
            return JsonResponse({'valid': False, 'message': 'Faltan datos.'}, status=400)

        try:
            service = get_object_or_404(Servicio, slug=service_slug, is_active=True)
            check_date = date_type.fromisoformat(date_str) if date_str else date_type.today()
            base_price = service.get_price_for_date(check_date)

            coupon = Coupon.objects.get(code=code)
            if not coupon.is_valid(check_date):
                return JsonResponse({'valid': False, 'message': 'Este cupón no es válido o ha expirado.'})

            if coupon.discount_type == Coupon.TYPE_FIXED and coupon.value > base_price:
                return JsonResponse({
                    'valid': False,
                    'message': 'El descuento en valor supera el precio de este servicio.',
                })

            final_price = int(coupon.apply(base_price))
            discount = int(base_price - final_price)
            return JsonResponse({
                'valid': True,
                'message': f'Cupón aplicado: {coupon.get_discount_type_display()} de {coupon.value}',
                'base_price': int(base_price),
                'discount': discount,
                'final_price': final_price,
            })
        except Coupon.DoesNotExist:
            return JsonResponse({'valid': False, 'message': 'Código de cupón no encontrado.'})
        except Exception as exc:  # pragma: no cover - fallback defensivo
            return JsonResponse({'valid': False, 'message': str(exc)}, status=400)


class BookingStepThreeView(TemplateView):
    """Paso 3 — Ingresar detalles de cliente y confirmar."""
    template_name = 'booking/step3_confirm.html'

    def get(self, request, service_slug, *args, **kwargs):
        service = get_object_or_404(Servicio, slug=service_slug, is_active=True)
        selected_date = request.GET.get('date')
        selected_time = request.GET.get('time')

        if not selected_date or not selected_time:
            return redirect('booking:step1')

        try:
            check_date = date_type.fromisoformat(selected_date)
        except ValueError:
            return redirect('booking:step1')

        form = AppointmentForm()
        return self.render_to_response({
            'service': service,
            'selected_date': selected_date,
            'selected_time': selected_time,
            'form': form,
        })

    def post(self, request, service_slug, *args, **kwargs):
        service = get_object_or_404(Servicio, slug=service_slug, is_active=True)
        selected_date = request.POST.get('date')
        selected_time = request.POST.get('time')
        coupon_code = request.POST.get('coupon_code', '').strip().upper()

        if not selected_date or not selected_time:
            return redirect('booking:step1')

        try:
            check_date = date_type.fromisoformat(selected_date)
            selected_hour, selected_minute = map(int, selected_time.split(':'))
        except (TypeError, ValueError):
            messages.error(request, 'Fecha u horario inválido.')
            return redirect('booking:step1')

        base_price = service.get_price_for_date(check_date)

        coupon = None
        final_price = base_price
        coupon_discount = 0
        if coupon_code:
            try:
                coupon = Coupon.objects.get(code=coupon_code)
                if not coupon.is_valid(check_date):
                    messages.warning(request, f'El cupón "{coupon_code}" no es válido o ha expirado.')
                    coupon = None
                elif coupon.discount_type == Coupon.TYPE_FIXED and coupon.value > base_price:
                    messages.warning(request, 'El descuento en valor supera el precio de este servicio.')
                    coupon = None
                else:
                    final_price = coupon.apply(base_price)
                    coupon_discount = base_price - final_price
            except Coupon.DoesNotExist:
                messages.warning(request, f'El cupón "{coupon_code}" no existe.')

        form = AppointmentForm(request.POST, request.FILES)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.service = service
            appointment.date = check_date
            appointment.start_time = time_type(selected_hour, selected_minute)
            appointment.final_price = final_price
            appointment.coupon_discount = coupon_discount
            appointment.coupon_code = coupon_code if coupon else ''
            appointment.save()

            if coupon:
                coupon.used_count += 1
                coupon.save(update_fields=['used_count'])

            try:
                notification_status = send_booking_notifications(request, appointment)
                if not notification_status['artist_sent']:
                    messages.warning(
                        request,
                        'Reserva guardada, pero no hay correo de notificación configurado para el estudio.',
                    )
            except Exception:
                logger.exception('Error enviando correos de reserva para %s', appointment.pk)
                messages.warning(
                    request,
                    'Reserva guardada correctamente, pero hubo un problema al enviar los correos.',
                )

            return redirect('booking:success', code=appointment.confirmation_code)

        return self.render_to_response({
            'service': service,
            'selected_date': selected_date,
            'selected_time': selected_time,
            'form': form,
        })


class BookingSuccessView(TemplateView):
    """Página de confirmación después de la reserva exitosa."""
    template_name = 'booking/success.html'

    def get(self, request, code, *args, **kwargs):
        appointment = get_object_or_404(Appointment, confirmation_code=code)
        return self.render_to_response({'appointment': appointment})
