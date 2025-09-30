from rest_framework.routers import DefaultRouter
from .views import LiveClassViewSet, LiveClassAttendeeViewSet

router = DefaultRouter()
router.register(r'classes', LiveClassViewSet, basename='classes')
router.register(r'attendees', LiveClassAttendeeViewSet, basename='class-attendees')

urlpatterns = router.urls
