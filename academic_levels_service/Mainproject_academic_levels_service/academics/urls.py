# academics/urls.py

from rest_framework.routers import DefaultRouter
from .views import AcademicLevelViewSet, ClassViewSet, DivisionViewSet

router = DefaultRouter()
router.register(r'academic-levels', AcademicLevelViewSet, basename='academiclevel')
router.register(r'classes', ClassViewSet, basename='class')
router.register(r'divisions', DivisionViewSet, basename='division')

urlpatterns = router.urls
