from rest_framework import serializers

from apps.customer.models import Customer


class CustomerSerializer(serializers.ModelSerializer):
    """Read/write serializer for Customer."""

    class Meta:
        model = Customer
        fields = ["id", "email", "full_name", "is_active", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_email(self, value: str) -> str:
        if Customer.objects.filter(email__iexact=value).exclude(id=self.instance.id if self.instance else None).exists():
            raise serializers.ValidationError("Email already in use.")
        return value.lower()