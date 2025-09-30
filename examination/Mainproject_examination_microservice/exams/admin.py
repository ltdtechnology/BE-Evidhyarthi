# exams/admin.py

from django.contrib import admin
from .models import ExamCategory, ExamTimetable, AdmitCard, ExamAttendance, PredefinedGrade, ExamResult

admin.site.register(ExamCategory)
admin.site.register(ExamTimetable)
admin.site.register(AdmitCard)
admin.site.register(ExamAttendance)
admin.site.register(PredefinedGrade)
admin.site.register(ExamResult)
