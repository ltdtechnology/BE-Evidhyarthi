from django.db import models

class LiveClass(models.Model):
    topic = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    subject = models.CharField(max_length=255)
    teacher_name = models.CharField(max_length=255)  # can also use teacher_id if you want
    class_name = models.CharField(max_length=50)
    division = models.CharField(max_length=20)
    live_link = models.URLField(blank=True, null=True)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    status = models.CharField(max_length=32, choices=[
        ("Upcoming", "Upcoming"),
        ("Completed", "Completed"),
        ("Cancelled", "Cancelled"),
    ], default="Upcoming")
    created_by_id = models.IntegerField()  # Admin/Teacher user id
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.topic

class LiveClassAttendee(models.Model):
    live_class = models.ForeignKey(LiveClass, on_delete=models.CASCADE, related_name="attendees")
    user_id = models.IntegerField()
    name = models.CharField(max_length=255)
    email = models.EmailField()
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("live_class", "user_id", "email")
