from django.contrib import admin
from .models import Remark

@admin.register(Remark)
class RemarkAdmin(admin.ModelAdmin):
    list_display = ('id', 'date', 'remark_type', 'title', 'sender_name', 'receiver_name', 'status')
    search_fields = ('title', 'sender_name', 'receiver_name', 'student_name')
    list_filter = ('remark_type', 'status', 'date')
