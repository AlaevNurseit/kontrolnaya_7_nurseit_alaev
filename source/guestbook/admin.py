from django.contrib import admin
from .models import Guestbook


class GuestbookAdmin(admin.ModelAdmin):
    list_display = ['autor_name', 'autor_email', 'created_at', 'updated_at', 'status']
    list_filter = ['status']
    search_fields =['autor_name', 'text']

admin.site.register(Guestbook, GuestbookAdmin)
