from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsCustomerOwnerOrAdmin(BasePermission):
    """Allow customers to view/edit their own record; admins have full access."""

    message = "You can only access your own customer record."

    def has_permission(self, request, view) -> bool:
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj) -> bool:
        if request.user.is_staff:
            return True
        if request.method in SAFE_METHODS:
            return obj.user_id == request.user.id
        return obj.user_id == request.user.id