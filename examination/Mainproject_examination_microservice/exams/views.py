from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import ExamCategory, ExamTimetable, AdmitCard, ExamAttendance, PredefinedGrade, ExamResult
from .serializers import (
    ExamCategorySerializer, ExamTimetableSerializer, AdmitCardSerializer,
    ExamAttendanceSerializer, PredefinedGradeSerializer, ExamResultSerializer
)
from .permissions import IsAdminOrTeacherFromJWT

class ExamCategoryViewSet(viewsets.ModelViewSet):
    queryset = ExamCategory.objects.all()
    serializer_class = ExamCategorySerializer
    permission_classes = [IsAdminOrTeacherFromJWT]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['name']  # Filter by category name

class ExamTimetableViewSet(viewsets.ModelViewSet):
    queryset = ExamTimetable.objects.all()
    serializer_class = ExamTimetableSerializer
    permission_classes = [IsAdminOrTeacherFromJWT]
    filterset_fields = ['exam_category_id', 'academic_level_id', 'class_id', 'division_id', 'subject']


class AdmitCardViewSet(viewsets.ModelViewSet):
    queryset = AdmitCard.objects.all()
    serializer_class = AdmitCardSerializer
    permission_classes = [IsAdminOrTeacherFromJWT]
    filterset_fields = ['student_id', 'exam_timetable_id', 'issued']


class ExamAttendanceViewSet(viewsets.ModelViewSet):
    queryset = ExamAttendance.objects.all()
    serializer_class = ExamAttendanceSerializer
    permission_classes = [IsAdminOrTeacherFromJWT]
    filterset_fields = ['student_id', 'exam_timetable_id', 'status']


class PredefinedGradeViewSet(viewsets.ModelViewSet):
    queryset = PredefinedGrade.objects.all()
    serializer_class = PredefinedGradeSerializer
    permission_classes = [IsAdminOrTeacherFromJWT]
    filterset_fields = ['grade', 'percentage_min', 'percentage_max']


class ExamResultViewSet(viewsets.ModelViewSet):
    queryset = ExamResult.objects.all()
    serializer_class = ExamResultSerializer
    permission_classes = [IsAdminOrTeacherFromJWT]
    filterset_fields = ['student_id', 'exam_timetable_id', 'grade']

