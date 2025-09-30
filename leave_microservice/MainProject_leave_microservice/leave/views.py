from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import LeaveType, LeaveBalance, LeaveRequest
from .serializers import LeaveTypeSerializer, LeaveBalanceSerializer, LeaveRequestSerializer
from .permissions import IsAdminOrSelfOrParent, CanApproveLeave
from django.db.models import Q
from django_filters.rest_framework import DjangoFilterBackend

# -------- Leave Type ViewSet --------
class LeaveTypeViewSet(viewsets.ModelViewSet):
    queryset = LeaveType.objects.all()
    serializer_class = LeaveTypeSerializer

# -------- Leave Balance ViewSet --------
class LeaveBalanceViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = LeaveBalanceSerializer

    def get_queryset(self):
        user = self.request.user
        # Only teachers can see their balance
        if getattr(user, "role", "").upper() == "TEACHER":
            return LeaveBalance.objects.filter(user_id=user.id)
        return LeaveBalance.objects.none()  # Empty for other roles

# -------- Leave Request ViewSet with Filters and Actions --------
class LeaveRequestViewSet(viewsets.ModelViewSet):
    queryset = LeaveRequest.objects.all().order_by("-request_date")
    serializer_class = LeaveRequestSerializer
    permission_classes = [IsAdminOrSelfOrParent]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = [
        'applicant_id',          # Student/Teacher/Admin/Parent user id
        'for_student_id',        # Student id (if parent applies for student)
        'leave_type',            # PK of LeaveType
        'status',                # Pending, Approved, Rejected, Cancelled
        # add others as needed
    ]

    def get_queryset(self):
        user = self.request.user
        qs = LeaveRequest.objects.all().order_by("-request_date")
        if user.role == "ADMIN":
            return qs
        elif user.role == "TEACHER":
            # See own + student/parent requests
            return qs.filter(
                Q(applicant_id=user.id) |
                Q(for_student_role="STUDENT") |
                Q(applicant_role="STUDENT") |
                Q(applicant_role="PARENT")
            )
        elif user.role == "PARENT":
            # Own requests + for their children
            return qs.filter(
                Q(applicant_id=user.id) |
                Q(for_student_id=user.id)
            )
        # Default: only own requests
        return qs.filter(
            Q(applicant_id=user.id) |
            Q(for_student_id=user.id)
        )

    def perform_create(self, serializer):
        user = self.request.user
        for_student_id = self.request.data.get("for_student_id")
        for_student_name = self.request.data.get("for_student_name", "")
        for_student_role = self.request.data.get("for_student_role", "STUDENT")
        if user.role == "PARENT" and for_student_id:
            serializer.save(
                applicant_id=user.id,
                applicant_name=user.username,
                applicant_role=user.role,
                for_student_id=for_student_id,
                for_student_name=for_student_name,
                for_student_role=for_student_role,
                status="Pending"
            )
        else:
            serializer.save(
                applicant_id=user.id,
                applicant_name=user.username,
                applicant_role=user.role,
                status="Pending"
            )

    @action(detail=True, methods=['post'], permission_classes=[CanApproveLeave])
    def approve(self, request, pk=None):
        leave = self.get_object()
        user = request.user
        if leave.status != "Pending":
            return Response({"error": "Only pending requests can be approved."}, status=400)
        leave.status = "Approved"
        leave.approver_id = user.id
        leave.approver_name = user.username
        leave.approver_role = user.role
        leave.remarks = request.data.get("remarks", "")
        leave.approved_rejected_at = timezone.now()
        leave.save()
        # Update leave balance
        bal = LeaveBalance.objects.get(user_id=leave.leave_user_id(), leave_type=leave.leave_type)
        bal.used += leave.number_of_days
        bal.save()
        return Response(LeaveRequestSerializer(leave).data)

    @action(detail=True, methods=['post'], permission_classes=[CanApproveLeave])
    def reject(self, request, pk=None):
        leave = self.get_object()
        user = request.user
        if leave.status != "Pending":
            return Response({"error": "Only pending requests can be rejected."}, status=400)
        leave.status = "Rejected"
        leave.approver_id = user.id
        leave.approver_name = user.username
        leave.approver_role = user.role
        leave.remarks = request.data.get("remarks", "")
        leave.approved_rejected_at = timezone.now()
        leave.save()
        return Response(LeaveRequestSerializer(leave).data)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        leave = self.get_object()
        user = request.user
        if user.id == leave.applicant_id or user.role == "ADMIN":
            if leave.status == "Pending":
                leave.status = "Cancelled"
                leave.save()
                return Response({"status": "Cancelled"})
            else:
                return Response({"error": "Only pending requests can be cancelled."}, status=400)
        return Response({"error": "You do not have permission to cancel this leave."}, status=403)
