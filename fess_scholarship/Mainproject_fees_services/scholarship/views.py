# scholarship/views.py

from rest_framework import viewsets, permissions
from .models import Scholarship, ScholarshipAllotment, ScholarshipCriteria
from .serializers import (
    ScholarshipSerializer, 
    ScholarshipAllotmentSerializer, 
    ScholarshipCriteriaSerializer
)
from .permissions import IsAdminFromJWT

class BaseAdminWriteViewSet(viewsets.ModelViewSet):
    """
    ViewSet base: only users with 'ADMIN' role can create/update/delete.
    Anyone authenticated (with a valid JWT) can read/list.
    """
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminFromJWT()]
        return [permissions.IsAuthenticated()]

class ScholarshipViewSet(BaseAdminWriteViewSet):
    queryset = Scholarship.objects.all()
    serializer_class = ScholarshipSerializer

class ScholarshipAllotmentViewSet(BaseAdminWriteViewSet):
    queryset = ScholarshipAllotment.objects.all()
    serializer_class = ScholarshipAllotmentSerializer

class ScholarshipCriteriaViewSet(BaseAdminWriteViewSet):
    queryset = ScholarshipCriteria.objects.all()
    serializer_class = ScholarshipCriteriaSerializer

# If you need a read-only ViewSet for some resources, inherit from viewsets.ReadOnlyModelViewSet instead!
