from django.contrib import admin
from .models import Patient, PatientDoctorMapping


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender', 'contact', 'created_by', 'created_at']
    list_filter = ['gender', 'created_at']
    search_fields = ['name', 'contact']


@admin.register(PatientDoctorMapping)
class PatientDoctorMappingAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'assigned_date']
    list_filter = ['assigned_date']
    search_fields = ['patient__name', 'doctor__name']
