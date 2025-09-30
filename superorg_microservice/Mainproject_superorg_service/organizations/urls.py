from django.urls import path
from .views import OrganizationCreateView, OrganizationDetailView, OrganizationByUserView

urlpatterns = [
    path('', OrganizationCreateView.as_view(), name='create-org'),
    path('<int:pk>/', OrganizationDetailView.as_view(), name='org-detail'),
    path('by-user/<int:user_id>/', OrganizationByUserView.as_view(), name='org-by-user'),
]
