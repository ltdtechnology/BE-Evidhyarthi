from rest_framework import serializers
from .models import (
    AcademicYear, FeeType, FeeHead, FeeInstallmentPlan, BankDetails,
    FeesReceipt, FeesReport
)

class AcademicYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicYear
        fields = '__all__'

class FeeTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeeType
        fields = '__all__'

class FeeHeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeeHead
        fields = '__all__'

class FeeInstallmentPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeeInstallmentPlan
        fields = '__all__'

class BankDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = BankDetails
        fields = '__all__'

class FeesReceiptSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeesReceipt
        fields = '__all__'

class FeesReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeesReport
        fields = '__all__'
