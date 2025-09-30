from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RemarkViewSet

router = DefaultRouter()
router.register(r'', RemarkViewSet, basename='remark')

urlpatterns = [
    path('', include(router.urls)),
]
