from django.db import models
from django.contrib.auth.models import User


class Doctor(models.Model):
    """
    Doctor model to store doctor information
    """
    name = models.CharField(max_length=200)
    specialization = models.CharField(max_length=200)
    contact = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    experience_years = models.IntegerField()
    qualification = models.CharField(max_length=300)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctors')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Dr. {self.name} - {self.specialization}"
