from django.contrib import admin
from .models import Organizer


@admin.register(Organizer)
class OrganizerAdmin(admin.ModelAdmin):

    list_display = ('name', 'email', 'phone')

    search_fields = ('name', 'email')