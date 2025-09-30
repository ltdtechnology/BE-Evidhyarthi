from rest_framework import serializers
from .models import LeaveType, LeaveBalance, LeaveRequest

class LeaveTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveType
        fields = '__all__'

class LeaveBalanceSerializer(serializers.ModelSerializer):
    leave_type = LeaveTypeSerializer(read_only=True)
    remaining = serializers.IntegerField(read_only=True)
    class Meta:
        model = LeaveBalance
        fields = ['id', 'user_id', 'user_name', 'user_role', 'leave_type', 'total', 'used', 'remaining']

class LeaveRequestSerializer(serializers.ModelSerializer):
    leave_type_name = serializers.CharField(source="leave_type.name", read_only=True)
    attachment_url = serializers.FileField(source="attachment", read_only=True)
    applicant_id = serializers.IntegerField(read_only=True)
    applicant_name = serializers.CharField(read_only=True)
    applicant_role = serializers.CharField(read_only=True)
    class Meta:
        model = LeaveRequest
        fields = [
            'id', 'applicant_id', 'applicant_name', 'applicant_role',
            'for_student_id', 'for_student_name', 'for_student_role',
            'leave_type', 'leave_type_name', 'request_date', 'from_date', 'to_date',
            'number_of_days', 'reason', 'contact_during_leave', 'attachment', 'attachment_url',
            'status', 'substitute_teacher', 'remarks',
            'approver_id', 'approver_name', 'approver_role', 'approved_rejected_at'
        ]
        read_only_fields = [
            'status', 'approver_id', 'approver_name', 'approver_role', 'approved_rejected_at'
        ]
