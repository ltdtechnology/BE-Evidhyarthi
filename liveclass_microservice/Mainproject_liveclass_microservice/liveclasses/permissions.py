from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminTeacherOrStudent(BasePermission):
    """
    - Admin/Teacher/Student: can view/join (GET)
    - Only Admin/Teacher can create/update/delete (POST/PATCH/DELETE)
    - Parents: denied
    """
    def has_permission(self, request, view):
        user = getattr(request, "user", None)
        role = getattr(user, "role", "").upper()
        if not getattr(user, "is_authenticated", False):
            return False
        if role not in ["ADMIN", "TEACHER", "STUDENT"]:
            return False
        if request.method in SAFE_METHODS:
            return True
        return role in ["ADMIN", "TEACHER"]
