from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Meeting, MeetingAttendee
from .serializers import MeetingSerializer, MeetingAttendeeSerializer
from .permissions import IsAdminTeacherOrParent
from django_filters.rest_framework import DjangoFilterBackend

class MeetingViewSet(viewsets.ModelViewSet):
    queryset = Meeting.objects.all().order_by('-date', '-start_time')
    serializer_class = MeetingSerializer
    permission_classes = [IsAdminTeacherOrParent]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['date', 'status', 'host_id']

    def perform_create(self, serializer):
        # Only Admin/Teacher can create
        user = self.request.user
        serializer.save(host_id=user.id)

    def get_queryset(self):
        user = self.request.user
        role = getattr(user, "role", "").upper()
        if role == "PARENT":
            # Parents see only meetings they are invited to (optional, adjust as needed)
            return Meeting.objects.filter(attendees__user_id=user.id)
        return super().get_queryset()

    @action(detail=True, methods=["post"])
    def join(self, request, pk=None):
        user = request.user
        meeting = self.get_object()
        attendee, created = MeetingAttendee.objects.get_or_create(
            meeting=meeting,
            user_id=user.id,
            defaults={
                "name": user.username,
                "email": user.email,
                "is_external": False,
            }
        )
        if not created:
            return Response({"detail": "Already joined."}, status=status.HTTP_400_BAD_REQUEST)
        return Response(MeetingAttendeeSerializer(attendee).data)

    @action(detail=True, methods=["post"])
    def leave(self, request, pk=None):
        user = request.user
        meeting = self.get_object()
        try:
            attendee = MeetingAttendee.objects.get(meeting=meeting, user_id=user.id)
            attendee.delete()
            return Response({"detail": "Left meeting."})
        except MeetingAttendee.DoesNotExist:
            return Response({"detail": "Not an attendee."}, status=status.HTTP_400_BAD_REQUEST)

class MeetingAttendeeViewSet(viewsets.ModelViewSet):
    queryset = MeetingAttendee.objects.all()
    serializer_class = MeetingAttendeeSerializer
    permission_classes = [IsAdminTeacherOrParent]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['meeting', 'user_id', 'email']
