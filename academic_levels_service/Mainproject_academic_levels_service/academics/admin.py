# academics/admin.py
from django.contrib import admin
from .models import AcademicLevel, Class, Division

admin.site.register(AcademicLevel)
admin.site.register(Class)
admin.site.register(Division)
