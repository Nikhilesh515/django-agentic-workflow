# Skill: DRF Permissions

## When to Load
- Implementing access control
- Custom permission classes
- Object-level authorization

## Patterns

### View-Level Permission
```python
from rest_framework.permissions import BasePermission


class IsAdminUser(BasePermission):
    message = "Admin access required."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)
```

### Object-Level Permission
```python
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.owner_id == request.user.id
```

### Composing Permissions
```python
from rest_framework.permissions import IsAuthenticated


class CanEditOwnProfile(IsAuthenticated):
    def has_object_permission(self, request, view, obj):
        return obj.user_id == request.user.id
```

## Checklist
- [ ] Inherits `BasePermission`
- [ ] `message` attribute set (clear error to user)
- [ ] `has_permission` for list-level checks
- [ ] `has_object_permission` for instance checks
- [ ] Test cases for both True and False paths
- [ ] No business logic beyond access control