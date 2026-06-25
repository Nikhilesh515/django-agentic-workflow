# Security Rules (BLOCKER if violated)

## Authentication
- All API endpoints require authentication by default (`IsAuthenticated`).
- Public endpoints explicitly opt-out with `AllowAny` + comment justifying why.
- JWT tokens short-lived (15 min access, 7 day refresh).
- Refresh token rotation enabled.

## Authorization
- Always check object-level permissions, not just view-level.
- Never trust client-supplied user IDs in URLs/payloads; use `request.user`.
- Role checks in dedicated permission classes, not in views.

## Input Validation
- All input validated through DRF serializers - never trust raw request.data.
- File uploads: validate type, size, and content (not just extension).
- String fields: max length enforced at serializer level.
- Numeric fields: min/max bounds enforced.

## Secrets
- Never log secrets, tokens, passwords, or PII.
- Never commit `.env` files.
- Use `django-environ` or similar for secret management.
- Different secrets per environment.

## SQL / ORM
- Use ORM; raw SQL only with justification and parameterization.
- Never use string interpolation in `.raw()` or `.extra()`.
- Use `select_related` / `prefetch_related` to avoid N+1 (also a perf issue).

## XSS / CSRF
- CSRF protection on all session-authenticated endpoints.
- Sanitize any HTML in user content (use `bleach` or similar).
- Response Content-Type correct; never render user HTML directly.

## Rate Limiting
- Auth endpoints throttled strictly (5/min for login).
- Sensitive endpoints (password change, email change) throttled.
- Public endpoints throttled by IP.

## HTTPS
- `SECURE_SSL_REDIRECT = True` in production.
- `SECURE_HSTS_SECONDS` set.
- `SESSION_COOKIE_SECURE = True`.
- `CSRF_COOKIE_SECURE = True`.

## Data Exposure
- Never expose `password`, `token`, or `secret_*` fields in serializers.
- Use `read_only_fields` for server-managed fields.
- Log only what's necessary; redact PII in logs.