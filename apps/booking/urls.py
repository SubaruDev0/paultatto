"""Patrones URL de Booking."""
from django.urls import path
from .views import (
    BookingStepOneView,
    BookingStepTwoView,
    BookingStepThreeView,
    BookingGetSlotsView,
    BookingSuccessView,
    BookingValidateCouponView,
)

app_name = 'booking'

urlpatterns = [
    path('', BookingStepOneView.as_view(), name='step1'),
    path('<slug:service_slug>/fecha/', BookingStepTwoView.as_view(), name='step2'),
    path('<slug:service_slug>/confirmar/', BookingStepThreeView.as_view(), name='step3'),
    path('slots/', BookingGetSlotsView.as_view(), name='get_slots'),
    path('validate-coupon/', BookingValidateCouponView.as_view(), name='validate_coupon'),
    path('confirmacion/<str:code>/', BookingSuccessView.as_view(), name='success'),
]
