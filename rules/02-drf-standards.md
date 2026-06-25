# DRF Standards

## View Choice
- Use `ModelViewSet` for full CRUD on a single model.
- Use `ViewSet` for actions that don't map cleanly to CRUD.
- Use `APIView` only for non-resource endpoints (webhooks, health, custom flows).
- Use `generics.*` when only a subset of CRUD is needed.
- Never use raw Django views for API endpoints.

## Serializers
- One serializer per use case (`*Serializer`, `*DetailSerializer`, `*WriteSerializer`).
- `Meta.model` set explicitly; never use `fields = "__all__"`.
- Field-level validation via `validate_<field>`.
- Object-level validation via `validate(self, attrs)`.
- Use `SerializerMethodField` sparingly; prefer model properties or annotations.
- Nested serializers are read-only by default; use `to_internal_value` for writable nested.
- Always specify `read_only_fields` and `extra_kwargs` for sensitive fields.

## Permissions
- Custom permission classes inherit from `BasePermission`.
- Permission methods: `has_permission` (list-level), `has_object_permission` (instance-level).
- Always set `default_permission_classes` in DRF settings.
- Use `IsAuthenticated` as the base; layer role/owner checks on top.
- Object permissions check both authentication and ownership.

## Authentication
- Default to JWT (`djangorestframework-simplejwt`) for new APIs.
- Use `TokenAuthentication` only for internal service-to-service.
- Session auth only for admin-facing endpoints.
- `DEFAULT_AUTHENTICATION_CLASSES` set explicitly, not relying on global default.

## URLs
- Use `DefaultRouter` for ViewSets.
- Register with `basename` explicitly when queryset is filtered.
- Use `routers.NestedSimpleRouter` for nested resources.

## Filtering
- Use `django-filter` with `DjangoFilterBackend` for field-exact filters.
- Use `SearchFilter` for free-text search.
- Use `OrderingFilter` for sortable fields; whitelist allowed fields.
- Never use `?query=`-style raw queries; always use filter backends.

## Pagination
- Default to `PageNumberPagination` with `page_size = 20`.
- Set `max_page_size` to prevent abuse (e.g., 100).
- Custom pagination class per project; configure in settings.
- `cursor_pagination` for large/streaming datasets.

## Throttling
- Apply `UserRateThrottle` with `DEFAULT_THROTTLE_RATES` in settings.
- Default rates: `anon = 100/hour`, `user = 1000/hour`.
- Custom throttle classes for sensitive endpoints (login, password reset).
- Use `ScopedRateThrottle` for per-endpoint control.

## Error Handling
- Custom exception handler in settings: `EXCEPTION_HANDLER`.
- Consistent error response shape: `{ "error": { "code": "...", "message": "...", "details": {} } }`.
- Never leak stack traces in production responses.
- Log full traceback server-side; return sanitized error to client.

## Versioning
- URL-based versioning: `/api/v1/`, `/api/v2/`.
- Default version set in settings.
- New versions require a new app instance, not in-place breaking changes.

## OpenAPI
- Use `drf-spectacular` for schema generation.
- Decorate viewsets with `@extend_schema` for documentation.
- Tag endpoints by app name.
- Document all error responses (`@extend_schema(responses=...)`).