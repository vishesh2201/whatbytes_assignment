from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Doctor
from .serializers import DoctorSerializer, DoctorWithPatientsSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Doctor CRUD operations
    """
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Return all doctors (not filtered by creator as per requirements)
        return Doctor.objects.all()
    
    def perform_create(self, serializer):
        # Automatically set the created_by field to the current user
        serializer.save(created_by=self.request.user)
    
    def retrieve(self, request, *args, **kwargs):
        # Return doctor details with assigned patients
        instance = self.get_object()
        serializer = DoctorWithPatientsSerializer(instance)
        return Response(serializer.data)
