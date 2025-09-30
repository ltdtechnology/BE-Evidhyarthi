from django.db import models

class Remark(models.Model):
    REMARK_TYPE_CHOICES = [
        ('academic', 'Academic'),
        ('behavior', 'Behavior'),
        ('health', 'Health'),
        ('disciplinary', 'Disciplinary'),
        ('general', 'General'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('responded', 'Responded'),
    ]
    date = models.DateField()
    remark_type = models.CharField(max_length=20, choices=REMARK_TYPE_CHOICES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    attachment = models.FileField(upload_to='remarks/', null=True, blank=True)

    sender_id = models.IntegerField()
    sender_name = models.CharField(max_length=100)
    sender_role = models.CharField(max_length=20)
    receiver_id = models.IntegerField()
    receiver_name = models.CharField(max_length=100)
    receiver_role = models.CharField(max_length=20)
    student_name = models.CharField(max_length=100, blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    reply = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
