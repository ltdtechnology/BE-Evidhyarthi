from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrSelfOrParent(BasePermission):
    """
    Allow admin, or the owner, or a parent applying for their child.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        user = request.user
        # Admin can do anything
        if user.role == "ADMIN":
            return True
        # Teacher/Student/Parent: can edit/cancel own pending
        if obj.status == "Pending" and (obj.applicant_id == user.id or obj.for_student_id == user.id):
            return True
        return request.method in SAFE_METHODS

class CanApproveLeave(BasePermission):
    """
    Admin: can approve any
    Teacher: can approve student/parent leave
    """
    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.role == "ADMIN":
            return True
        if user.role == "TEACHER":
            # Teacher can approve only student or parent requests
            if obj.for_student_role == "STUDENT" or (not obj.for_student_id and obj.applicant_role == "STUDENT"):
                return True
            if obj.applicant_role == "PARENT":
                return True
        return False
