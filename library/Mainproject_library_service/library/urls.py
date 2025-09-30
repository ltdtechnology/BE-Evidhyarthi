from rest_framework.routers import DefaultRouter
from .views import (
    LibraryCardViewSet, BookViewSet, BookIssueViewSet, BookReturnViewSet, BookRequestViewSet
)

router = DefaultRouter()
router.register('cards', LibraryCardViewSet, basename='librarycard')
router.register('books', BookViewSet, basename='book')
router.register('issues', BookIssueViewSet, basename='bookissue')
router.register('returns', BookReturnViewSet, basename='bookreturn')
router.register('requests', BookRequestViewSet, basename='bookrequest')

urlpatterns = router.urls
