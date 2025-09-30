# academics/permissions.py

from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminFromJWT(BasePermission):
    """
    Only ADMINs can POST, PUT, DELETE. Others can only GET.
    """

    def has_permission(self, request, view):
        # This assumes your JWT role is in request.user.role (via your custom JWT auth)
        user = getattr(request, "user", None)
        if request.method in SAFE_METHODS:
            return getattr(user, "is_authenticated", False)
        return getattr(user, "role", "").upper() == "ADMIN"
