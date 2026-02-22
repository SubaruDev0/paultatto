"""Admin de Scheduling."""
from django.contrib import admin
from .models import WorkSchedule, BlockedDate


@admin.register(WorkSchedule)
class WorkScheduleAdmin(admin.ModelAdmin):
    list_display = ['get_day_of_week_display', 'start_time', 'end_time', 'is_active']
    list_editable = ['start_time', 'end_time', 'is_active']


@admin.register(BlockedDate)
class BlockedDateAdmin(admin.ModelAdmin):
    list_display = ['date', 'reason']
    list_editable = ['reason']
    ordering = ['date']
