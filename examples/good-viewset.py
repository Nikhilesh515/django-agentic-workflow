from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from apps.customer.models import Customer
from apps.customer.serializers import CustomerSerializer
from apps.customer.permissions import IsCustomerOwnerOrAdmin


class CustomerViewSet(viewsets.ModelViewSet):
    """ViewSet for customer accounts."""

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated, IsCustomerOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["is_active"]
    search_fields = ["email", "full_name"]
    ordering_fields = ["created_at", "email"]
    ordering = ["-created_at"]
    lookup_field = "id"