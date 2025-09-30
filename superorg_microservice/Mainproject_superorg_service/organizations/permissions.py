from rest_framework import permissions

class IsSuperAdmin(permissions.BasePermission):
    """
    Only allows users with 'role' claim == SUPERADMIN in JWT.
    """
    def has_permission(self, request, view):
        return getattr(request.user, "role", None) == "SUPERADMIN"
