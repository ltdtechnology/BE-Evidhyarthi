from rest_framework.routers import DefaultRouter
from .views import MeetingViewSet, MeetingAttendeeViewSet

router = DefaultRouter()
router.register(r'meetings', MeetingViewSet, basename='meetings')
router.register(r'attendees', MeetingAttendeeViewSet, basename='attendees')

urlpatterns = router.urls
