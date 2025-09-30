from rest_framework import serializers
from .models import Scholarship, ScholarshipAllotment, ScholarshipCriteria

class ScholarshipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Scholarship
        fields = '__all__'

class ScholarshipAllotmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScholarshipAllotment
        fields = '__all__'

class ScholarshipCriteriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScholarshipCriteria
        fields = '__all__'
