# scholarship/permissions.py

from rest_framework.permissions import BasePermission

class IsAdminFromJWT(BasePermission):
    """
    Allow access only to users with 'ADMIN' role from JWT token.
    Works with ScholarshipProxyUser and ScholarshipJWTRemoteAuth.
    """
    def has_permission(self, request, view):
        # request.user is your ScholarshipProxyUser (not a Django model instance)
        user = getattr(request, "user", None)
        # Defensive: Ensure the attribute exists and is not AnonymousUser
        if user and getattr(user, "is_authenticated", False):
            return getattr(user, "role", "").upper() == "ADMIN"
        return False

class IsAdminOrTeacherFromJWT(BasePermission):
    """
    Allow access only to users with 'ADMIN' or 'TEACHER' role.
    """
    def has_permission(self, request, view):
        user = getattr(request, "user", None)
        if user and getattr(user, "is_authenticated", False):
            return getattr(user, "role", "").upper() in ["ADMIN", "TEACHER"]
        return False

# You can add more classes for STUDENT, PARENT, etc., as needed.
