from django.db import models

class LeaveType(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class LeaveRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Cancelled', 'Cancelled'),
    ]
    applicant_id = models.IntegerField()  # From JWT (user id)
    applicant_name = models.CharField(max_length=255)  # From JWT
    applicant_role = models.CharField(max_length=32)  # From JWT

    # If parent applies for child, these fields are filled:
    for_student_id = models.IntegerField(null=True, blank=True)
    for_student_name = models.CharField(max_length=255, blank=True)
    for_student_role = models.CharField(max_length=32, blank=True)

    leave_type = models.ForeignKey(LeaveType, on_delete=models.CASCADE)
    request_date = models.DateField(auto_now_add=True)
    from_date = models.DateField()
    to_date = models.DateField()
    number_of_days = models.PositiveIntegerField()
    reason = models.TextField()
    contact_during_leave = models.CharField(max_length=255, blank=True)
    attachment = models.FileField(upload_to='leave_attachments/', null=True, blank=True)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='Pending')
    substitute_teacher = models.CharField(max_length=255, blank=True)
    remarks = models.TextField(blank=True)
    approver_id = models.IntegerField(null=True, blank=True)
    approver_name = models.CharField(max_length=255, blank=True)
    approver_role = models.CharField(max_length=32, blank=True)
    approved_rejected_at = models.DateTimeField(null=True, blank=True)

    def leave_user_id(self):
        return self.for_student_id if self.for_student_id else self.applicant_id

    def leave_user_role(self):
        return self.for_student_role if self.for_student_id else self.applicant_role

    def __str__(self):
        return f"{self.applicant_name} ({self.leave_type.name}) {self.status}"

class LeaveBalance(models.Model):
    user_id = models.IntegerField()
    user_name = models.CharField(max_length=255)
    user_role = models.CharField(max_length=32)
    leave_type = models.ForeignKey(LeaveType, on_delete=models.CASCADE)
    total = models.PositiveIntegerField(default=0)
    used = models.PositiveIntegerField(default=0)

    @property
    def remaining(self):
        return self.total - self.used

    def __str__(self):
        return f"{self.user_name} - {self.leave_type.name}"
