# from rest_framework.routers import DefaultRouter
# from .views import (
#     AcademicYearViewSet, FeeTypeViewSet, FeeHeadViewSet, FeeInstallmentPlanViewSet, BankDetailsViewSet
# )

# router = DefaultRouter()
# router.register('academic-years', AcademicYearViewSet)
# router.register('fee-types', FeeTypeViewSet)
# router.register('fee-heads', FeeHeadViewSet)
# router.register('installment-plans', FeeInstallmentPlanViewSet)
# router.register('bank-details', BankDetailsViewSet)

# urlpatterns = router.urls
# from django.urls import path
# from .views import FeesReceiptDetailView,FeesReportListView

# urlpatterns = [
#     path('reports/', FeesReportListView.as_view(), name='fees-report-list'),

#     path('receipt/<int:id>/', FeesReceiptDetailView.as_view(), name='fees-receipt-detail'),
# ]


from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import (
    AcademicYearViewSet,
    FeeTypeViewSet,
    FeeHeadViewSet,
    FeeInstallmentPlanViewSet,
    BankDetailsViewSet,
    FeesReceiptDetailView,
    FeesReportListView,
)

router = DefaultRouter()
router.register('academic-years', AcademicYearViewSet, basename='academicyear')
router.register('fee-types', FeeTypeViewSet, basename='feetype')
router.register('fee-heads', FeeHeadViewSet, basename='feehead')
router.register('installment-plans', FeeInstallmentPlanViewSet, basename='installmentplan')
router.register('bank-details', BankDetailsViewSet, basename='bankdetails')

urlpatterns = router.urls + [
    path('reports/', FeesReportListView.as_view(), name='fees-report-list'),
    path('receipt/<int:id>/', FeesReceiptDetailView.as_view(), name='fees-receipt-detail'),
]
