from rest_framework import viewsets, permissions
from .models import LibraryCard, Book, BookIssue, BookReturn, BookRequest
from .serializers import (
    LibraryCardSerializer, BookSerializer, BookIssueSerializer,
    BookReturnSerializer, BookRequestSerializer
)
from .permissions import IsAdminRole  # <-- Use new permission class

class BaseAdminWriteViewSet(viewsets.ModelViewSet):
    """
    Allow GET to authenticated, allow POST/PUT/DELETE only to ADMIN.
    """
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminRole()]
        return [permissions.IsAuthenticated()]

class LibraryCardViewSet(BaseAdminWriteViewSet):
    queryset = LibraryCard.objects.all()
    serializer_class = LibraryCardSerializer

class BookViewSet(BaseAdminWriteViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookIssueViewSet(BaseAdminWriteViewSet):
    queryset = BookIssue.objects.all()
    serializer_class = BookIssueSerializer

class BookReturnViewSet(BaseAdminWriteViewSet):
    queryset = BookReturn.objects.all()
    serializer_class = BookReturnSerializer

class BookRequestViewSet(BaseAdminWriteViewSet):
    queryset = BookRequest.objects.all()
    serializer_class = BookRequestSerializer
