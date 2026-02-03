from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Doctor
        fields = ['id', 'name', 'specialization', 'contact', 'email', 
                  'experience_years', 'qualification', 'created_by', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']
    
    def validate_contact(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Contact must contain only digits.")
        if len(value) < 10:
            raise serializers.ValidationError("Contact must be at least 10 digits.")
        return value
    
    def validate_experience_years(self, value):
        if value < 0 or value > 70:
            raise serializers.ValidationError("Experience years must be between 0 and 70.")
        return value
    
    def validate_email(self, value):
        # Check for unique email, excluding current instance if updating
        if self.instance:
            if Doctor.objects.exclude(pk=self.instance.pk).filter(email=value).exists():
                raise serializers.ValidationError("A doctor with this email already exists.")
        else:
            if Doctor.objects.filter(email=value).exists():
                raise serializers.ValidationError("A doctor with this email already exists.")
        return value


class DoctorWithPatientsSerializer(serializers.ModelSerializer):
    patients = serializers.SerializerMethodField()
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Doctor
        fields = ['id', 'name', 'specialization', 'contact', 'email', 
                  'experience_years', 'qualification', 'created_by', 'patients', 'created_at', 'updated_at']
    
    def get_patients(self, obj):
        mappings = obj.patient_mappings.all()
        return [{
            'id': mapping.patient.id,
            'name': mapping.patient.name,
            'age': mapping.patient.age,
            'gender': mapping.patient.gender,
            'mapping_id': mapping.id,
            'assigned_date': mapping.assigned_date
        } for mapping in mappings]
