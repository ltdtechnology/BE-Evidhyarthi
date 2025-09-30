from django.db import models

class Organization(models.Model):
    name = models.CharField(max_length=255, unique=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    logo = models.ImageField(upload_to="org_logos/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class OrgUserRole(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    user_id = models.IntegerField()  # From Auth microservice
    role = models.CharField(max_length=20)  # "ADMIN", "TEACHER"

    def __str__(self):
        return f"{self.organization} - {self.user_id} ({self.role})"

class OrgModule(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    module_key = models.CharField(max_length=100)
    enabled = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.organization} - {self.module_key} ({'Enabled' if self.enabled else 'Disabled'})"
