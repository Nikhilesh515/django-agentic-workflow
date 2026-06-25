# API Design Rules

## REST Conventions
- Resource names are plural nouns: `/api/v1/orders/`, not `/api/v1/order/`.
- Nested resources max 2 levels: `/api/v1/users/{id}/orders/` is fine; `/api/v1/users/{id}/orders/{id}/items/{id}/` is not (use a separate endpoint).
- Use kebab-case in URL paths (see `rules/07-naming.md:22`).
- Trailing slash consistency: pick one (trailing slash is Django/DRF default) and stick to it.
- HTTP methods are the verbs; URLs are the nouns.

## HTTP Method Semantics
- `GET`: safe, idempotent, no side effects, cacheable.
- `POST`: create a new resource, non-idempotent (unless idempotency key provided).
- `PUT`: full replacement of a resource, idempotent.
- `PATCH`: partial update of a resource, idempotent.
- `DELETE`: remove a resource, idempotent (repeated delete of same resource = same result).
- Never use `GET` for state-changing operations.
- Never use `POST` for idempotent operations when `PUT`/`DELETE` applies.

## Status Codes
- `200 OK`: successful GET, PUT, PATCH, DELETE (with body).
- `201 Created`: successful POST that creates a resource (include `Location` header).
- `204 No Content`: successful DELETE with no body, or PUT that returns no body.
- `400 Bad Request`: validation error, malformed input.
- `401 Unauthorized`: missing/invalid auth (include `WWW-Authenticate` header).
- `403 Forbidden`: authenticated but not allowed.
- `404 Not Found`: resource does not exist (or existence is hidden from the user).
- `405 Method Not Allowed`: method not supported for this endpoint (include `Allow` header).
- `409 Conflict`: duplicate, stale version, concurrent modification.
- `422 Unprocessable Entity`: valid syntax but business rule violation (use sparingly).
- `429 Too Many Requests`: rate limited (include `Retry-After` header).
- `500 Internal Server Error`: unexpected server error.
- See `rules/11-error-handling.md` for error response shape and taxonomy.

## Auth Flow Status Codes
- **Register**
  - `201 Created` on success (user created, return token or redirect).
  - `400 Bad Request` if validation fails (missing fields, weak password, bad email).
  - `409 Conflict` if the resource already exists (duplicate email/username).
- **Login**
  - `200 OK` on success (return token pair).
  - `401 Unauthorized` if credentials are invalid (never `403` — the caller is not authenticated).
  - `429 Too Many Requests` if rate-limited.
- **Token Refresh**
  - `200 OK` on success.
  - `401 Unauthorized` if token is expired or revoked.
  - `429 Too Many Requests` if rate-limited.
- **Logout (blacklist token)**
  - `204 No Content` on success (blacklist the refresh token).
  - `401 Unauthorized` if caller is not authenticated.

## Idempotency
- `GET`, `PUT`, `DELETE` are idempotent by design — ensure your implementation preserves this.
- `POST` is non-idempotent. For idempotent creates, accept an `Idempotency-Key` header.
- Store the key + request hash; on reuse: return the cached response if payload matches, 409 if it differs.
- Idempotency keys have a TTL (e.g., 24 hours); expired keys allow retry.

## Partial Updates
- Use `PATCH` for partial updates, not `PUT` (PUT replaces the whole resource).
- `PATCH` with `{"field": null}` sets the field to null; omitting the field leaves it unchanged.
- Document this clearly — clients often confuse "omitted" vs "explicit null".
- Use a separate `*WriteSerializer` for PATCH if the field set differs from PUT.

## Bulk Operations
- For bulk create: `POST /api/v1/orders/bulk/` with an array body.
- For bulk update: `PATCH /api/v1/orders/bulk/` with an array of `{id, ...fields}`.
- For bulk delete: `DELETE /api/v1/orders/bulk/` with a list of IDs in the body.
- Bulk endpoints have a max items limit (e.g., 100) to prevent abuse.
- Bulk responses include per-item results: `[{"id": ..., "status": "created"}, {"id": ..., "error": "..."}]`.
- Partial success: return 200 with per-item status, not 207 (DRF doesn't natively support 207).

## Filtering, Sorting, Pagination
- See `rules/02-drf-standards.md:37-47` for filtering backends.
- Filter params: `?field=value&field2=value2` (exact), `?field__gt=value` (lookups via django-filter).
- Sort: `?ordering=-created_at` (DRF `OrderingFilter`).
- Pagination: `?page=2&page_size=20` (DRF `PageNumberPagination`).
- Never accept unbounded `page_size` (enforce `max_page_size`, see `rules/02-drf-standards.md:45`).
- For nested resource lists: paginate at the top level, not per nested item.

## Response Envelope
- Default: return the resource directly (no envelope) — DRF convention.
- If enveloping: `{"data": ..., "meta": {"page": 1, "total": 100}}` — be consistent across all endpoints.
- Never mix enveloped and non-enveloped responses in the same API version.
- Pagination metadata goes in the DRF pagination structure (`count`, `next`, `previous`, `results`).

## Versioning
- URL-based: `/api/v1/`, `/api/v2/` (see `rules/02-drf-standards.md:62-64`).
- New versions require a new app instance, not in-place breaking changes.
- Deprecation: mark old version deprecated via `Deprecation` and `Sunset` HTTP headers.
- Support overlap: run v1 and v2 simultaneously for at least one release cycle.
- Never break a published version in place — create v(n+1).

## Asynchronous Operations
- For long-running operations: return `202 Accepted` with a `Location` header pointing to a status endpoint.
- Status endpoint: `GET /api/v1/jobs/{id}/` returns `{"status": "pending|running|completed|failed", "result": ...}`.
- Use Celery for the background work (see `skills/celery-tasks/SKILL.md`).
- Never block the HTTP request on a long computation (see `rules/06-performance.md:22`).

## File Uploads
- Use `multipart/form-data` for file uploads.
- Validate type, size, and content (not just extension) — see `rules/04-security.md:16`.
- Return a file resource (with URL, size, content-type), not the raw file.
- For large files: use a presigned URL flow (upload to S3, then notify the API).
- Never accept file paths from the client as the upload mechanism.

## Content Negotiation
- Default: `application/json`.
- Support `Accept` header for format selection if multiple formats are offered.
- Return `406 Not Acceptable` for unsupported formats.
- Never vary response shape based on `Accept` within the same version (use a different version).

## Conventions to Avoid
- No `?action=create` — use the HTTP method.
- No RPC-style endpoints (`/api/v1/createOrder/`) — use REST (`POST /api/v1/orders/`).
- No verbs in URL paths (`/api/v1/orders/get/`) — the method is the verb.
- No query-param-based auth (`?api_key=...`) — use headers.
- No unencrypted endpoints in production (see `rules/04-security.md:42`).
