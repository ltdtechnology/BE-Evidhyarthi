from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminRole(BasePermission):
    """
    Allow access only to users with 'ADMIN' role from JWT token.
    """

    def has_permission(self, request, view):
        user = getattr(request, "user", None)
        # Accept both string "ADMIN" and "admin" just in case
        return (
            getattr(user, "is_authenticated", False) and 
            getattr(user, "role", "").upper() == "ADMIN"
        )
