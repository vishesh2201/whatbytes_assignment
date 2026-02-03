from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Patient, PatientDoctorMapping
from .serializers import (
    PatientSerializer, 
    PatientDoctorMappingSerializer,
    PatientWithDoctorsSerializer
)


class PatientViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Patient CRUD operations
    """
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Users can only see patients they created
        return Patient.objects.filter(created_by=self.request.user)
    
    def perform_create(self, serializer):
        # Automatically set the created_by field to the current user
        serializer.save(created_by=self.request.user)
    
    def retrieve(self, request, *args, **kwargs):
        # Return patient details with assigned doctors
        instance = self.get_object()
        serializer = PatientWithDoctorsSerializer(instance)
        return Response(serializer.data)


class PatientDoctorMappingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Patient-Doctor Mapping operations
    """
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Users can only see mappings for their patients
        return PatientDoctorMapping.objects.filter(patient__created_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        # Validate that the patient belongs to the current user
        patient_id = request.data.get('patient')
        try:
            patient = Patient.objects.get(id=patient_id, created_by=request.user)
        except Patient.DoesNotExist:
            return Response(
                {'error': 'Patient not found or you do not have permission to assign doctors to this patient.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    @action(detail=False, methods=['get'], url_path='patient/(?P<patient_id>[^/.]+)')
    def get_by_patient(self, request, patient_id=None):
        """
        Get all doctors assigned to a specific patient
        """
        try:
            patient = Patient.objects.get(id=patient_id, created_by=request.user)
        except Patient.DoesNotExist:
            return Response(
                {'error': 'Patient not found or you do not have permission.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        mappings = PatientDoctorMapping.objects.filter(patient=patient)
        serializer = self.get_serializer(mappings, many=True)
        return Response(serializer.data)
