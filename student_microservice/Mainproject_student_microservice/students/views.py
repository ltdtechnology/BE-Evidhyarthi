from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer
from .permissions import IsAdminOrTeacherFromJWT

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAdminOrTeacherFromJWT]
    filterset_fields = ['division_id', 'class_id','academic_level_id']  # Add more fields as needed

