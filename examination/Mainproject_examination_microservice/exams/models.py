# exams/models.py

from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class ExamCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    max_marks = models.PositiveIntegerField()

    def __str__(self):
        return self.name

class ExamTimetable(models.Model):
    exam_category_id = models.IntegerField()     # From ExamCategory MS or same MS
    academic_level_id = models.IntegerField()    # From academics MS
    class_id = models.IntegerField()             # From academics MS
    division_id = models.IntegerField()          # From academics MS
    subject = models.CharField(max_length=100)
    exam_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_marks = models.PositiveIntegerField()
    min_marks = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.subject} on {self.exam_date}"

class AdmitCard(models.Model):
    student_id = models.IntegerField()           # From student MS
    exam_timetable_id = models.IntegerField()    # From this MS
    issued = models.BooleanField(default=False)
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"AdmitCard {self.student_id} - {self.exam_timetable_id}"

class ExamAttendance(models.Model):
    student_id = models.IntegerField()           # From student MS
    exam_timetable_id = models.IntegerField()    # From this MS
    status = models.CharField(max_length=10, choices=[
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
    ], default='present')
    marked_by = models.IntegerField(null=True, blank=True)   # Admin/Teacher User ID
    marked_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student_id} - {self.exam_timetable_id} ({self.status})"

class PredefinedGrade(models.Model):
    grade = models.CharField(max_length=5)
    percentage_min = models.FloatField()
    percentage_max = models.FloatField()
    grade_point = models.FloatField()
    remarks = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.grade}: {self.percentage_min}-{self.percentage_max}"

class ExamResult(models.Model):
    student_id = models.IntegerField()
    exam_timetable_id = models.IntegerField()
    total_marks_obtained = models.PositiveIntegerField()
    percentage = models.FloatField()
    grade = models.CharField(max_length=5)
    remarks = models.CharField(max_length=100, blank=True, null=True)
    declared_by = models.IntegerField(null=True, blank=True)   # Admin/Teacher User ID
    declared_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_id} - {self.exam_timetable_id}: {self.grade}"
