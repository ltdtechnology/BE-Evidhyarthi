from rest_framework import serializers
from .models import Meeting, MeetingAttendee

class MeetingAttendeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeetingAttendee
        fields = "__all__"

class MeetingSerializer(serializers.ModelSerializer):
    host_id = serializers.IntegerField(read_only=True)
    attendees = serializers.SerializerMethodField()

    class Meta:
        model = Meeting
        fields = "__all__"

    def get_attendees(self, obj):
        return MeetingAttendeeSerializer(obj.attendees.all(), many=True).data
