from django.contrib import admin
from .models import Scholarship, ScholarshipAllotment, ScholarshipCriteria

admin.site.register(Scholarship)
admin.site.register(ScholarshipAllotment)
admin.site.register(ScholarshipCriteria)
