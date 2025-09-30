from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Remark
from .serializers import RemarkSerializer, RemarkReplySerializer
from .permissions import IsSenderOrReceiver, IsAuthenticatedTeacherOrParent

class RemarkViewSet(viewsets.ModelViewSet):
    serializer_class = RemarkSerializer
    permission_classes = [IsAuthenticatedTeacherOrParent]

    def get_queryset(self):
        user = self.request.user
        sent = self.request.query_params.get("sent")
        # Always use uppercase for consistency
        user_role = (user.role or "").upper()
        if sent == "1":
            # Show remarks sent by this user in their current role
            return Remark.objects.filter(
                sender_id=user.id,
                sender_role=user_role
            ).order_by("-created_at")
        else:
            # Show only remarks received by this user in their current role
            return Remark.objects.filter(
                receiver_id=user.id,
                receiver_role=user_role
            ).order_by("-created_at")

    def perform_create(self, serializer):
        user = self.request.user
        serializer.save(
            sender_id=user.id,
            sender_name=user.username,
            sender_role=user.role.upper(),
            status='pending'
        )

    def get_permissions(self):
        if self.action in ['update', 'partial_update', 'destroy', 'reply']:
            return [IsSenderOrReceiver()]
        return [IsAuthenticatedTeacherOrParent()]

    @action(detail=True, methods=['post'])
    def reply(self, request, pk=None):
        remark = self.get_object()
        user = request.user
        if user.id != remark.receiver_id:
            return Response({"error": "Only the receiver can reply."}, status=403)
        serializer = RemarkReplySerializer(remark, data={
            "reply": request.data.get("reply", ""),
            "status": "responded"
        }, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(RemarkSerializer(remark).data)
