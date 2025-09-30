# from rest_framework.routers import DefaultRouter
# from .views import ScholarshipViewSet, ScholarshipAllotmentViewSet, ScholarshipCriteriaViewSet

# router = DefaultRouter()
# router.register('scholarships', ScholarshipViewSet)
# router.register('allotments', ScholarshipAllotmentViewSet)
# router.register('criteria', ScholarshipCriteriaViewSet)

# urlpatterns = router.urls

from rest_framework.routers import DefaultRouter

from .views import ScholarshipViewSet, ScholarshipAllotmentViewSet, ScholarshipCriteriaViewSet

router = DefaultRouter()
router.register('scholarships', ScholarshipViewSet, basename='scholarship')
router.register('allotments', ScholarshipAllotmentViewSet, basename='allotment')
router.register('criteria', ScholarshipCriteriaViewSet, basename='criteria')

urlpatterns = router.urls
