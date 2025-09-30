# academics/models.py

from django.db import models

class AcademicLevel(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Class(models.Model):
    name = models.CharField(max_length=30)
    academic_level = models.ForeignKey(AcademicLevel, on_delete=models.CASCADE, related_name='classes')

    def __str__(self):
        return f"{self.name} ({self.academic_level.name})"

class Division(models.Model):
    name = models.CharField(max_length=5)
    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='divisions')

    def __str__(self):
        return f"{self.name} ({self.class_obj.name})"
