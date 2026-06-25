# Skill: DRF Views and Viewsets

## When to Load
- Creating endpoints
- Choosing between ViewSet, APIView, generics
- Implementing custom actions

## Decision Tree
- Full CRUD on a model -> `ModelViewSet`
- Subset of CRUD -> `generics.ListCreateAPIView`, etc.
- Action that doesn't map to CRUD -> `ViewSet` with `@action`
- Webhook / health / non-resource -> `APIView`

## Patterns

### ModelViewSet with Filters
```python
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.select_related("profile").all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["is_active", "role"]
    search_fields = ["email", "first_name", "last_name"]
    ordering_fields = ["created_at", "email"]
    ordering = ["-created_at"]
```

### Custom Action
```python
from rest_framework.decorators import action
from rest_framework.response import Response


class UserViewSet(viewsets.ModelViewSet):
    @action(detail=True, methods=["post"], permission_classes=[IsSelf])
    def change_password(self, request, pk=None):
        user = self.get_object()
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user.set_password(serializer.validated_data["new_password"])
        user.save()
        return Response({"status": "password updated"})
```

### APIView for Non-Resource
```python
from rest_framework.views import APIView
from rest_framework.response import Response


class HealthCheckView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        return Response({"status": "ok"})
```

## Checklist
- [ ] Queryset has `select_related` / `prefetch_related`
- [ ] `permission_classes` set explicitly
- [ ] `authentication_classes` set explicitly
- [ ] `filter_backends` configured if list endpoint
- [ ] `pagination_class` set (or rely on global default)
- [ ] `throttle_classes` set for sensitive actions
- [ ] Custom actions have explicit `permission_classes`