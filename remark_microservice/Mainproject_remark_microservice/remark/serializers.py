from rest_framework import serializers
from .models import Remark

class RemarkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Remark
        fields = '__all__'
        read_only_fields = [
            'sender_id', 'sender_name', 'sender_role', 'status',
            'reply', 'created_at', 'updated_at'
        ]

class RemarkReplySerializer(serializers.ModelSerializer):
    class Meta:
        model = Remark
        fields = ['reply', 'status']
