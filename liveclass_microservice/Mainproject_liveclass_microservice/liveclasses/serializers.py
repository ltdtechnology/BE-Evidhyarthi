from rest_framework import serializers
from .models import LiveClass, LiveClassAttendee

class LiveClassAttendeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LiveClassAttendee
        fields = "__all__"

class LiveClassSerializer(serializers.ModelSerializer):
    attendees = serializers.SerializerMethodField()
    class Meta:
        model = LiveClass
        fields = "__all__"
        read_only_fields = ["created_by_id"]

    def get_attendees(self, obj):
        return LiveClassAttendeeSerializer(obj.attendees.all(), many=True).data
