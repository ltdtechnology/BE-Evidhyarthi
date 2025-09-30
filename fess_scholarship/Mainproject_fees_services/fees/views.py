from rest_framework import viewsets, permissions, generics
from .models import (
    AcademicYear, FeeType, FeeHead, FeeInstallmentPlan, BankDetails,
    FeesReceipt, FeesReport
)
from .serializers import (
    AcademicYearSerializer, FeeTypeSerializer, FeeHeadSerializer, 
    FeeInstallmentPlanSerializer, BankDetailsSerializer,
    FeesReceiptSerializer, FeesReportSerializer,
)
from .permissions import IsAdminRole

class BaseAdminWriteViewSet(viewsets.ModelViewSet):
    """
    Allows GET/list/retrieve to any authenticated user.
    Only ADMIN can create/update/delete.
    """
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminRole()]
        return [permissions.IsAuthenticated()]

class AcademicYearViewSet(BaseAdminWriteViewSet):
    queryset = AcademicYear.objects.all()
    serializer_class = AcademicYearSerializer

class FeeTypeViewSet(BaseAdminWriteViewSet):
    queryset = FeeType.objects.all()
    serializer_class = FeeTypeSerializer

class FeeHeadViewSet(BaseAdminWriteViewSet):
    queryset = FeeHead.objects.all()
    serializer_class = FeeHeadSerializer

class FeeInstallmentPlanViewSet(BaseAdminWriteViewSet):
    queryset = FeeInstallmentPlan.objects.all()
    serializer_class = FeeInstallmentPlanSerializer

class BankDetailsViewSet(BaseAdminWriteViewSet):
    queryset = BankDetails.objects.all()
    serializer_class = BankDetailsSerializer

# Read-only endpoints for receipt and report
class FeesReceiptDetailView(generics.RetrieveAPIView):
    queryset = FeesReceipt.objects.all()
    serializer_class = FeesReceiptSerializer
    lookup_field = "id"

class FeesReportListView(generics.ListAPIView):
    queryset = FeesReport.objects.all()
    serializer_class = FeesReportSerializer
