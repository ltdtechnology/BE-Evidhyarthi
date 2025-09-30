from django.db import models

class Meeting(models.Model):
    topic = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    agenda = models.TextField(blank=True)
    host_id = models.IntegerField()  # user id of host (admin/teacher)
    meeting_link = models.URLField(blank=True, null=True)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    status = models.CharField(max_length=32, choices=[
        ("Upcoming", "Upcoming"),
        ("Completed", "Completed"),
        ("Cancelled", "Cancelled"),
    ], default="Upcoming")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.topic

class MeetingAttendee(models.Model):
    meeting = models.ForeignKey(Meeting, on_delete=models.CASCADE, related_name="attendees")
    user_id = models.IntegerField()  # from auth MS
    name = models.CharField(max_length=255)
    email = models.EmailField()
    is_external = models.BooleanField(default=False)
    joined_at = models.DateTimeField(auto_now_add=True)
    # Add more fields as needed, e.g. phone

    class Meta:
        unique_together = ("meeting", "user_id", "email")

    def __str__(self):
        return f"{self.name} ({'external' if self.is_external else 'internal'})"
