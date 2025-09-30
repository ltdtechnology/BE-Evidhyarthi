from django.db import models

# Create your models here.

class Scholarship(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=30)  # e.g. 'Merit', 'Need'
    applicable_classes = models.CharField(max_length=100)
    amount = models.CharField(max_length=20)  # e.g. '₹10,000' or '15%'
    applies_on = models.CharField(max_length=100)  # e.g. 'Full Fee', 'Tuition'
    documents = models.CharField(max_length=200)
    source = models.CharField(max_length=50)
    validity = models.CharField(max_length=50)
    status = models.BooleanField(default=True)
    def __str__(self):
        return self.name

class ScholarshipAllotment(models.Model):
    student = models.CharField(max_length=100)
    student_class = models.CharField(max_length=20)
    division = models.CharField(max_length=10)
    scholarship = models.ForeignKey(Scholarship, on_delete=models.CASCADE)
    amount = models.CharField(max_length=20)
    applies_on = models.CharField(max_length=100)
    validity = models.CharField(max_length=50)
    status = models.CharField(max_length=20)
    authority = models.CharField(max_length=50)
    documents = models.CharField(max_length=200)
    remarks = models.CharField(max_length=200)
    def __str__(self):
        return f"{self.student} - {self.scholarship.name}"

class ScholarshipCriteria(models.Model):
    category = models.CharField(max_length=50)
    title = models.CharField(max_length=100)
    description = models.TextField()
    requirements = models.TextField()
    applicable_scholarships = models.CharField(max_length=200)
    def __str__(self):
        return self.title
