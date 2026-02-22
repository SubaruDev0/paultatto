"""Servicios admin."""
from django.contrib import admin
from .models import ServicioCategory, Servicio


@admin.register(ServicioCategory)
class ServicioCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order']


@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'duration_minutes', 'price', 'is_active', 'is_featured', 'order']
    list_filter = ['category', 'is_active', 'is_featured']
    list_editable = ['is_active', 'is_featured', 'order']
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Información', {
            'fields': ('category', 'name', 'slug', 'description', 'image'),
        }),
        ('Precio y duración', {
            'fields': ('price', 'duration_minutes'),
        }),
        ('Configuración', {
            'fields': ('is_active', 'is_featured', 'order'),
        }),
    )
