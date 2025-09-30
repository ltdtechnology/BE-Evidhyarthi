# exams/urls.py

from rest_framework.routers import DefaultRouter
from .views import (
    ExamCategoryViewSet, ExamTimetableViewSet, AdmitCardViewSet,
    ExamAttendanceViewSet, PredefinedGradeViewSet, ExamResultViewSet
)

router = DefaultRouter()
router.register(r'categories', ExamCategoryViewSet, basename='examcategory')
router.register(r'timetable', ExamTimetableViewSet, basename='examtimetable')
router.register(r'admitcards', AdmitCardViewSet, basename='admitcard')
router.register(r'attendance', ExamAttendanceViewSet, basename='examattendance')
router.register(r'grades', PredefinedGradeViewSet, basename='grade')
router.register(r'results', ExamResultViewSet, basename='examresult')

urlpatterns = router.urls
