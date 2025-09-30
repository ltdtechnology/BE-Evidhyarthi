# exams/permissions.py

from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrTeacherFromJWT(BasePermission):
    """
    Only ADMIN and TEACHER can POST, PUT, DELETE. Others can only GET.
    """

    def has_permission(self, request, view):
        user = getattr(request, "user", None)
        if request.method in SAFE_METHODS:
            return getattr(user, "is_authenticated", False)
        return getattr(user, "role", "").upper() in ["ADMIN", "TEACHER"]
