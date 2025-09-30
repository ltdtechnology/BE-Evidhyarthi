from rest_framework import generics, permissions
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import Organization, OrgUserRole
from .serializers import OrganizationCreateSerializer, OrganizationRetrieveSerializer
from .permissions import IsSuperAdmin
from .authentication import OrgJWTRemoteAuth

class OrganizationCreateView(generics.CreateAPIView):
    queryset = Organization.objects.all()
    serializer_class = OrganizationCreateSerializer
    authentication_classes = [OrgJWTRemoteAuth]
    permission_classes = [permissions.IsAuthenticated, IsSuperAdmin]
    parser_classes = [MultiPartParser, FormParser]   # Support file upload

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            print("ORG CREATION ERRORS:", serializer.errors)  # <-- Error debug print!
            return Response(serializer.errors, status=400)
        self.perform_create(serializer)
        return Response(serializer.data, status=201)

class OrganizationDetailView(generics.RetrieveAPIView):
    queryset = Organization.objects.all()
    serializer_class = OrganizationRetrieveSerializer
    authentication_classes = [OrgJWTRemoteAuth]
    permission_classes = [permissions.IsAuthenticated]

class OrganizationByUserView(generics.RetrieveAPIView):
    serializer_class = OrganizationRetrieveSerializer
    authentication_classes = [OrgJWTRemoteAuth]
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        user_id = self.kwargs['user_id']
        org_role = OrgUserRole.objects.filter(user_id=user_id).first()
        if not org_role:
            from rest_framework.exceptions import NotFound
            raise NotFound("Organization not found for user_id.")
        return org_role.organization
