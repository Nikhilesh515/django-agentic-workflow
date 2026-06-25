# Logging & Observability Rules

## Logging Framework
- Use Python's `logging` module; configure via `LOGGING` in settings.
- One logger per app: `logger = logging.getLogger("apps.<app_name>")`.
- Never use `print()` in production code (use `logger`).
- Never use `print()` in management commands (use `self.stdout.write` or `logger`).

## Log Levels
- `DEBUG`: detailed diagnostic info, disabled in production.
- `INFO`: lifecycle events (startup, shutdown, migrations, scheduled tasks).
- `WARNING`: degraded behavior, fallbacks, rate-limit hits, retries.
- `ERROR`: unhandled exceptions, failed operations, data integrity issues.
- `CRITICAL`: system-wide failures requiring immediate intervention.
- Never log at INFO level in hot paths (per-request logging belongs at DEBUG).

## Structured Logging
- Use JSON-formatted logs in production (`python-json-logger` or similar).
- Every log entry includes: `timestamp`, `level`, `logger`, `message`.
- Include a `request_id` / correlation ID on every request-scoped log line.
- Use a logging middleware to inject `request_id` into the log context.

## Correlation IDs
- Generate a unique `request_id` per HTTP request (UUID4).
- Attach to the logging context via `contextvars` or a logging filter.
- Include in API responses as an `X-Request-ID` response header.
- Accept incoming `X-Request-ID` header (validate format, max 128 chars).
- Propagate to downstream service calls and Celery tasks.

## What to Log
- API requests: method, path, status code, duration (at INFO or via metrics).
- Authentication events: login success/failure, token refresh, logout.
- Authorization denials: 403 responses with user and resource.
- Data mutations: model create/update/delete on sensitive models.
- Celery tasks: task start, success, failure, retry.
- Migration runs: applied migrations.
- Configuration changes: settings overrides, feature flags.

## Automatic Django/DRF Logging
- Django's `django.request` logger automatically emits 4xx/5xx responses at WARNING/ERROR. You do not need to add explicit `logger.info` calls in views or exception handlers for standard request logging.
- DRF's default exception handler logs `ParseError`, `NotAuthenticated`, `PermissionDenied`, etc. via the `django.request` logger.
- A codebase with zero `logger.info(...)` in application code is NOT a logging violation — the framework is doing the work. Reviewers should check that the LOGGING dict configures handlers for `django.request`, not that every view has a logger call.
- Explicit app-level logging (e.g., `logger.info("user %s registered", user.pk)`) is only needed for domain events that Django does not log automatically.

## What NOT to Log
- Passwords, tokens, API keys, refresh tokens, session IDs.
- PII: full email, phone, SSN, card numbers, addresses (redact or hash).
- Request bodies of file uploads.
- Full stack traces at INFO level (log at ERROR, redact in production).
- Never log `request.data` wholesale — it may contain secrets.

## PII Redaction
- Define a `PII_FIELDS` set in settings (field names to redact).
- Use a custom logging filter that masks values of PII fields.
- Redact patterns: `password=***`, `email=u***@example.com`, `token=***`.
- Log only the last 4 digits of card numbers, phone numbers.
- Validate redaction with a test that greps logs for PII patterns.

## Request Logging Middleware
- Log every request with: method, path, status, duration, user_id, request_id.
- Exclude health-check endpoints (`/health/`, `/ping/`) from request logging.
- Use `django.utils.timezone.now()` for timestamps, not `time.time()`.
- Measure duration with `time.monotonic()` (not `timezone.now()`).

## Error Logging
- Log all 5xx responses at ERROR with request context.
- Log 4xx at WARNING only for unexpected patterns (not every 400).
- Include stack trace for 5xx (full), sanitize for 4xx (no internal paths).
- Use `logger.exception()` inside exception handlers (auto-includes traceback).
- Never log the raw `request.body` when handling `ParseError` or `UnsupportedMediaType`.

## Celery Task Logging
- Log task start at INFO: `task_id`, `task_name`, `args` (redacted).
- Log task success at INFO: `task_id`, `duration`.
- Log task failure at ERROR: `task_id`, `exception`, `traceback`.
- Log task retry at WARNING: `task_id`, `retry_count`, `delay`.
- Propagate `request_id` from the originating request to the task.

## Log Storage & Retention
- Production logs to a centralized system (ELK, Loki, CloudWatch, Datadog).
- Set retention policies: 7 days hot, 30 days warm, 1 year cold (audits).
- Never store logs in the database (use a log shipper, not a Django model).
- Rotate local log files in dev (use `RotatingFileHandler`).

## Metrics (companion to logs)
- Track request count, latency, error rate per endpoint.
- Track Celery task queue depth, task duration, failure rate.
- Track database query count and duration per request (in dev).
- Use `django-prometheus` or OpenTelemetry for instrumentation.
- Alert on: 5xx rate > 1%, p99 latency > 2s, queue depth > threshold.
