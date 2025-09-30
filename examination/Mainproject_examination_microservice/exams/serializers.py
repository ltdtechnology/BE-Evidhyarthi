# exams/serializers.py

from rest_framework import serializers
from .models import ExamCategory, ExamTimetable, AdmitCard, ExamAttendance, PredefinedGrade, ExamResult

class ExamCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamCategory
        fields = '__all__'

class ExamTimetableSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamTimetable
        fields = '__all__'

class AdmitCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmitCard
        fields = '__all__'

class ExamAttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamAttendance
        fields = '__all__'

class PredefinedGradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PredefinedGrade
        fields = '__all__'

class ExamResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamResult
        fields = '__all__'
