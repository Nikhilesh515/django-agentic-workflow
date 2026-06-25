# Error Handling Rules

## Exception Hierarchy
- Define a base `DomainError(Exception)` in `apps/common/exceptions.py`.
- Domain errors inherit from `DomainError`: `ValidationError`, `NotFoundError`, `ConflictError`, `PermissionDeniedError`, `BusinessRuleError`.
- Never raise raw `Exception` or `ValueError` from domain code — use specific domain exceptions.
- DRF exceptions (`serializers.ValidationError`, `exceptions.PermissionDenied`) are for the framework boundary only.

## Where to Raise
- **Serializers**: raise `serializers.ValidationError` for input issues.
- **Permissions**: raise `exceptions.PermissionDenied` / `NotAuthenticated`.
- **Models / services / domain logic**: raise domain exceptions.
- **Views**: never raise; catch domain exceptions and translate to HTTP responses.
- Never let an exception bubble to the client unhandled (use the DRF exception handler).

## DRF Exception Handler
- Set `EXCEPTION_HANDLER` in DRF settings to a custom handler.
- The custom handler:
  1. Catches domain exceptions and maps them to HTTP responses.
  2. Delegates to DRF's default handler for framework exceptions.
  3. Ensures the consistent error response shape (see `rules/02-drf-standards.md:57`).
  4. Logs the full traceback server-side at ERROR.
  5. Returns a sanitized error to the client (no stack trace).
- Never leak internal file paths, class names, or SQL in error responses.

## Error Response Shape
- Consistent structure per `rules/02-drf-standards.md:57`:
  ```json
  { "error": { "code": "...", "message": "...", "details": {} } }
  ```
- `code`: machine-readable, snake_case, stable across versions (e.g., `invalid_email`, `out_of_stock`).
- `message`: human-readable, safe for the client, no internal details.
- `details`: optional, field-level errors or additional context.
- For validation errors, `details` maps field names to error lists (DRF's default shape).

## Error Code Taxonomy
- Maintain a registry of error codes per app in `apps/<app>/error_codes.py`.
- Codes are namespaced: `<app>_<error>` (e.g., `order_out_of_stock`, `auth_token_expired`).
- Every code has: code, HTTP status, default message, whether it's retryable.
- Never reuse a code for a different meaning (codes are a public contract).
- Document codes in the OpenAPI schema (see `rules/02-drf-standards.md:66`).

## HTTP Status Code Usage
- 400: validation error, malformed input, domain validation failure.
- 401: missing or invalid authentication token.
- 403: authenticated but not authorized for this resource.
- 404: resource not found (never reveal existence of a forbidden resource — return 404, not 403, if the user shouldn't know it exists).
- 409: conflict (duplicate, stale version, concurrent modification).
- 410: gone (soft-deleted resource explicitly).
- 422: semantically valid but business rule violation (use sparingly; 400 is acceptable).
- 429: rate limited (include `Retry-After` header).
- 500: unexpected server error (log full trace, return generic message).

## Validation Errors
- Field-level: `serializers.ValidationError({"field": ["reason"]})`.
- Object-level: `raise serializers.ValidationError("reason")` or `{"detail": "reason"}`.
- Non-field: use `non_field_errors` key (DRF default).
- Never return a flat string for validation errors — always a structured object.
- Multiple errors on the same field: list of strings, not a single string.

## 404 vs 403 (Information Leak Prevention)
- If a resource exists but the user lacks permission: return 404 (not 403) when the user should not know it exists.
- If the resource's existence is public but the action is restricted: 403.
- Never confirm a resource exists to an unauthorized user via a 403 on a private resource.

## Graceful Degradation
- If a non-critical dependency fails (e.g., email service), degrade gracefully:
  - Queue the action for retry (Celery).
  - Return a partial success with a warning, not a 500.
  - Log the failure at WARNING.
- Never fail a write operation because a read-only side-effect (notification, analytics) failed.

## Idempotency Errors
- For idempotent endpoints (PUT, DELETE): repeated identical requests return the same result, not 409.
- For non-idempotent creates with idempotency keys: 409 on key reuse with a different payload; return the original response on identical payload.

## Logging on Errors
- All 5xx: log at ERROR with full traceback, request_id, user_id, path.
- All 4xx from domain exceptions: log at INFO (expected business flow).
- Unexpected 4xx (ParseError, Throttled): log at WARNING.
- See `rules/10-logging-observability.md` for PII redaction in error logs.

## Never
- Never use `except: pass` or `except Exception: pass` (see `rules/03-clean-code.md:32-33`).
- Never catch an exception you don't intend to handle (let it propagate).
- Never swallow a database `IntegrityError` without logging.
- Never return a 200 with an error body (use the correct 4xx/5xx status).
- Never expose the traceback or internal class names in the response.
