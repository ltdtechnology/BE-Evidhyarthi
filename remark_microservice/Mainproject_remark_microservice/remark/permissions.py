from rest_framework import permissions

class IsSenderOrReceiver(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        user = request.user
        return user.id == obj.sender_id or user.id == obj.receiver_id

class IsAuthenticatedTeacherOrParent(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            (request.user.role in ["TEACHER", "PARENT"])
        )
