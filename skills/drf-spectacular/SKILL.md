# Skill: drf-spectacular (OpenAPI)

## When to Load
- Generating OpenAPI schema (mandated by `rules/02-drf-standards.md:67`).
- Annotating viewsets with `@extend_schema`.
- Documenting query params, request/response schemas, error responses.
- Customizing the schema for non-standard endpoints.

## Key Patterns

### Configuration
```python
# settings.py
INSTALLED_APPS = [
    # ...
    "drf_spectacular",
]

REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    # ... other DRF settings
}

SPECTACULAR_SETTINGS = {
    "TITLE": "My Project API",
    "DESCRIPTION": "Description of the API.",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "COMPONENT_SPLIT_REQUEST": True,  # separate request/response serializers
    "TAGS": [
        {"name": "Orders", "description": "Order management endpoints"},
        {"name": "Users", "description": "User management endpoints"},
    ],
}
```

### Basic ViewSet Annotation
```python
from drf_spectacular.utils import extend_schema, OpenApiResponse
from .serializers import OrderSerializer, OrderDetailSerializer, OrderWriteSerializer


@extend_schema(
    tags=["Orders"],
    responses={200: OrderDetailSerializer},
)
@extend_schema_view(
    list=extend_schema(
        tags=["Orders"],
        parameters=[OrderFilterSerializer],  # query params
        responses={200: OrderSerializer(many=True)},
    ),
    create=extend_schema(
        request=OrderWriteSerializer,
        responses={201: OrderDetailSerializer, 400: ErrorResponseSerializer},
    ),
)
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
```

### Custom Action Annotation
```python
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample


class OrderViewSet(viewsets.ModelViewSet):

    @extend_schema(
        tags=["Orders"],
        request=CancelOrderSerializer,
        responses={200: OrderDetailSerializer, 409: ErrorResponseSerializer},
        description="Cancel an order. Returns 409 if the order has already shipped.",
    )
    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        ...
```

### Query Parameters
```python
from drf_spectacular.utils import extend_schema, OpenApiParameter


@extend_schema(
    parameters=[
        OpenApiParameter("status", str, enum=["pending", "shipped", "cancelled"], description="Filter by status"),
        OpenApiParameter("created_after", date, description="Filter by creation date"),
    ],
    responses={200: OrderSerializer(many=True)},
)
```
- For `django-filter`: use a serializer to describe the filters, or let `django-filter` introspection handle it.
- Use `OpenApiParameter` for params not covered by `django-filter`.

### Request/Response Split
```python
@extend_schema(
    request=OrderWriteSerializer,      # what the client sends
    responses={201: OrderDetailSerializer},  # what the server returns
)
```
- Always specify both `request` and `responses` explicitly.
- Use `COMPONENT_SPLIT_REQUEST = True` to generate separate `OrderWriteSerializer` and `OrderDetailSerializer` components.

### Error Responses
```python
from drf_spectacular.utils import extend_schema, OpenApiResponse


@extend_schema(
    responses={
        200: OrderSerializer,
        400: OpenApiResponse(response=ErrorResponseSerializer, description="Validation error"),
        401: OpenApiResponse(description="Authentication required"),
        403: OpenApiResponse(description="Not authorized"),
        404: OpenApiResponse(description="Order not found"),
    },
)
```
- Document all error responses per `rules/02-drf-standards.md:70`.
- Use the error response shape from `rules/11-error-handling.md`.

### Examples
```python
from drf_spectacular.utils import extend_schema, OpenApiExample


@extend_schema(
    request=OrderWriteSerializer,
    responses={201: OrderDetailSerializer},
    examples=[
        OpenApiExample(
            "Create order",
            value={"user": "uuid-here", "items": [{"product": "uuid", "quantity": 2}]},
            request_only=True,
        ),
        OpenApiExample(
            "Order response",
            value={"id": "uuid", "status": "pending", "total": "99.99"},
            response_only=True,
        ),
    ],
)
```

### Schema Generation
```bash
# Generate schema file
python manage.py spectacular --color --file schema.yml

# Or serve it at an endpoint
# urls.py
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]
```

### Paginated Responses
```python
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema


@extend_schema(
    responses={200: OrderSerializer(many=True)},  # drf-spectacular auto-wraps in pagination
)
```
- `drf-spectacular` automatically wraps list responses with the configured pagination class.
- No need to manually create a paginated serializer.

### Authentication Documentation
```python
SPECTACULAR_SETTINGS = {
    # ...
    "SECURITY": [{"bearerAuth": []}],
    "COMPONENTS": {
        "securitySchemes": {
            "bearerAuth": {
                "type": "http",
                "scheme": "bearer",
                "bearerFormat": "JWT",
            }
        }
    },
}
```

## Common Pitfalls

| Pitfall | Fix |
|---|---|
| Schema missing custom actions | Use `@extend_schema` on the `@action` method |
| Schema shows wrong serializer | Explicitly set `request` and `responses` |
| Query params not documented | Use `OpenApiParameter` or a filter serializer |
| Error responses missing | Always specify 400/401/403/404 in `responses` |
| Schema out of date | Generate in CI; fail if `spectacular --color --file` produces a diff |
| Tags wrong | Set `tags` on every viewset; configure `TAGS` in settings |
| Pagination not reflected | Ensure `DEFAULT_PAGINATION_CLASS` is set in DRF settings |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Schema generation | `rules/02-drf-standards.md:67` mandates drf-spectacular; this gives the patterns |
| Error response docs | Aligns with `rules/02-drf-standards.md:70` and `rules/11-error-handling.md` |
| Tagging | Aligns with `rules/02-drf-standards.md:69` (tag by app name) |
| Versioning | Aligns with `rules/02-drf-standards.md:62` (URL-based versioning) |

## Checklist
- [ ] `drf_spectacular` in `INSTALLED_APPS`
- [ ] `DEFAULT_SCHEMA_CLASS` set in DRF settings
- [ ] `SPECTACULAR_SETTINGS` configured (TITLE, VERSION, TAGS)
- [ ] Every viewset has `@extend_schema` with `tags`
- [ ] `request` and `responses` specified explicitly on all create/update actions
- [ ] Error responses documented (400, 401, 403, 404 as applicable)
- [ ] Query parameters documented via `OpenApiParameter` or filter serializer
- [ ] Schema endpoint served at `/api/schema/`
- [ ] Swagger UI / ReDoc served at `/api/docs/` or `/api/redoc/`
- [ ] Schema generation checked in CI (fail on drift)
