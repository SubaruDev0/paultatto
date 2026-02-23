"""Admin de Booking."""
from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = [
        'confirmation_code', 'client_name', 'client_phone',
        'tattoo_zone', 'service', 'date', 'start_time', 'end_time', 'status', 'created_at',
    ]
    list_filter = ['status', 'date', 'service']
    search_fields = ['client_name', 'client_phone', 'confirmation_code', 'tattoo_zone']
    list_editable = ['status']
    ordering = ['-date', '-start_time']
    readonly_fields = ['confirmation_code', 'created_at', 'updated_at']
    date_hierarchy = 'date'
    fieldsets = (
        ('📅 Cita', {
            'fields': ('service', 'date', 'start_time', 'end_time', 'status'),
        }),
        ('👤 Cliente', {
            'fields': (
                'client_name', 'client_phone', 'client_email',
                'tattoo_idea', 'tattoo_size_cm', 'tattoo_zone', 'reference_image', 'notes',
            ),
        }),
        ('🔑 Sistema', {
            'fields': ('confirmation_code', 'created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
