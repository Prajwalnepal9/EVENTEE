from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'venue',
        'start_date',
        'status',
        'is_featured',
    )

    list_filter = (
        'status',
        'category',
        'is_featured',
    )

    search_fields = (
        'title',
        'description',
    )

    prepopulated_fields = {
        'slug': ('title',)
    }