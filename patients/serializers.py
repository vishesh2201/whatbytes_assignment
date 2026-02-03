from rest_framework import serializers
from .models import Patient, PatientDoctorMapping
from doctors.serializers import DoctorSerializer


class PatientSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Patient
        fields = ['id', 'name', 'age', 'gender', 'contact', 'address', 
                  'medical_history', 'created_by', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']
    
    def validate_age(self, value):
        if value < 0 or value > 150:
            raise serializers.ValidationError("Age must be between 0 and 150.")
        return value
    
    def validate_contact(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Contact must contain only digits.")
        if len(value) < 10:
            raise serializers.ValidationError("Contact must be at least 10 digits.")
        return value


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.specialization', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = ['id', 'patient', 'patient_name', 'doctor', 'doctor_name', 
                  'doctor_specialization', 'assigned_date', 'notes']
        read_only_fields = ['id', 'assigned_date']
    
    def validate(self, data):
        # Check if the mapping already exists
        patient = data.get('patient')
        doctor = data.get('doctor')
        
        if self.instance is None:  # Only check on creation
            if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
                raise serializers.ValidationError("This patient is already assigned to this doctor.")
        
        return data


class PatientWithDoctorsSerializer(serializers.ModelSerializer):
    doctors = serializers.SerializerMethodField()
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Patient
        fields = ['id', 'name', 'age', 'gender', 'contact', 'address', 
                  'medical_history', 'created_by', 'doctors', 'created_at', 'updated_at']
    
    def get_doctors(self, obj):
        mappings = obj.doctor_mappings.all()
        return [{
            'id': mapping.doctor.id,
            'name': mapping.doctor.name,
            'specialization': mapping.doctor.specialization,
            'mapping_id': mapping.id,
            'assigned_date': mapping.assigned_date
        } for mapping in mappings]
