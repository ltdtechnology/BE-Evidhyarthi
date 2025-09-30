# academics/views.py

from rest_framework import viewsets
from .models import AcademicLevel, Class, Division
from .serializers import AcademicLevelSerializer, ClassSerializer, DivisionSerializer
from .permissions import IsAdminFromJWT

class AcademicLevelViewSet(viewsets.ModelViewSet):
    queryset = AcademicLevel.objects.all()
    serializer_class = AcademicLevelSerializer
    permission_classes = [IsAdminFromJWT]

class ClassViewSet(viewsets.ModelViewSet):
    queryset = Class.objects.all()
    serializer_class = ClassSerializer
    permission_classes = [IsAdminFromJWT]

class DivisionViewSet(viewsets.ModelViewSet):
    queryset = Division.objects.all()
    serializer_class = DivisionSerializer
    permission_classes = [IsAdminFromJWT]
