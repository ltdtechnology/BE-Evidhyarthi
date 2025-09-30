from django.contrib import admin
from .models import LeaveType, LeaveBalance, LeaveRequest

@admin.register(LeaveType)
class LeaveTypeAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']

@admin.register(LeaveBalance)
class LeaveBalanceAdmin(admin.ModelAdmin):
    list_display = ['id', 'user_id', 'leave_type', 'total', 'used', 'remaining']
    search_fields = ['user_id']
    list_filter = ['leave_type']

@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'applicant_id', 'applicant_name', 'applicant_role',
        'for_student_id', 'for_student_name', 'for_student_role',
        'leave_type', 'from_date', 'to_date', 'number_of_days',
        'status', 'approver_id', 'approved_rejected_at'
    ]
    search_fields = ['applicant_name', 'for_student_name']
    list_filter = ['status', 'leave_type']
