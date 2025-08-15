from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_time', 'end_time', 'location')
    list_filter = ('start_time', 'end_time', 'location')  # Add sidebar filters
    search_fields = ('title', 'location', 'description')  # Search by more fields
    ordering = ('-start_time',)  # Show latest events first
    date_hierarchy = 'start_time'  # Date navigation by start_time

    fieldsets = (
        ('Event Details', {
            'fields': ('title', 'description', 'location')
        }),
        ('Schedule', {
            'fields': ('start_time', 'end_time')
        }),
    )