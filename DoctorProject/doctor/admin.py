from django.contrib import admin
from .models import Doctor

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'dname', 'specialization', 'mobile', 'email')
    list_filter = ('specialization',)