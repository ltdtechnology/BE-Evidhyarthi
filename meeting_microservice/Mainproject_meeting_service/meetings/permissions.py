from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminTeacherOrParent(BasePermission):
    """
    - Only Admin/Teacher/Parent can access
    - Only Admin/Teacher can create (POST, PUT, DELETE)
    - Parent can only GET (view/join)
    """

    def has_permission(self, request, view):
        user = getattr(request, "user", None)
        role = getattr(user, "role", "").upper()
        if not getattr(user, "is_authenticated", False):
            return False
        if role not in ["ADMIN", "TEACHER", "PARENT"]:
            return False
        if request.method in SAFE_METHODS:
            return True
        # Only ADMIN/TEACHER can create/update/delete
        return role in ["ADMIN", "TEACHER"]
