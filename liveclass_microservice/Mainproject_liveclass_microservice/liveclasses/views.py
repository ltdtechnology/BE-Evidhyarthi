from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import LiveClass, LiveClassAttendee
from .serializers import LiveClassSerializer, LiveClassAttendeeSerializer
from .permissions import IsAdminTeacherOrStudent
from django_filters.rest_framework import DjangoFilterBackend

class LiveClassViewSet(viewsets.ModelViewSet):
    queryset = LiveClass.objects.all().order_by('-date', '-start_time')
    serializer_class = LiveClassSerializer
    permission_classes = [IsAdminTeacherOrStudent]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['date', 'status', 'subject', 'class_name', 'division', 'teacher_name']

    def perform_create(self, serializer):
        user = self.request.user
        serializer.save(created_by_id=user.id)

    def get_queryset(self):
        user = self.request.user
        role = getattr(user, "role", "").upper()
        if role == "STUDENT":
            # Show all live classes (filter by student class if needed)
            return LiveClass.objects.all()
        return super().get_queryset()

    @action(detail=True, methods=["post"])
    def join(self, request, pk=None):
        user = request.user
        live_class = self.get_object()
        attendee, created = LiveClassAttendee.objects.get_or_create(
            live_class=live_class,
            user_id=user.id,
            defaults={
                "name": user.username,
                "email": user.email,
            }
        )
        if not created:
            return Response({"detail": "Already joined."}, status=status.HTTP_400_BAD_REQUEST)
        return Response(LiveClassAttendeeSerializer(attendee).data)

    @action(detail=True, methods=["post"])
    def leave(self, request, pk=None):
        user = request.user
        live_class = self.get_object()
        try:
            attendee = LiveClassAttendee.objects.get(live_class=live_class, user_id=user.id)
            attendee.delete()
            return Response({"detail": "Left class."})
        except LiveClassAttendee.DoesNotExist:
            return Response({"detail": "Not an attendee."}, status=status.HTTP_400_BAD_REQUEST)

class LiveClassAttendeeViewSet(viewsets.ModelViewSet):
    queryset = LiveClassAttendee.objects.all()
    serializer_class = LiveClassAttendeeSerializer
    permission_classes = [IsAdminTeacherOrStudent]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['live_class', 'user_id', 'email']
