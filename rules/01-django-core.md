# Django Core Rules

## Project Layout
- One Django app per bounded context. Apps must be self-contained.
- Apps live in `project/apps/<app_name>/`.
- Shared code in `project/apps/common/` (utilities, base classes).
- Configuration in `project/config/` (settings, urls, wsgi, asgi).
- Settings split by environment: `base.py`, `dev.py`, `prod.py`, `test.py`.

## Apps
- App name = singular noun, lowercase, no underscores if avoidable (e.g., `user`, `order`).
- `apps.py` uses `default_auto_field = "django.db.models.BigAutoField"`.
- Every app has `__init__.py`, `apps.py`, `models/`, `serializers/`, `views/`, `urls.py`, `tests/`, `admin.py`, `migrations/`.

## Models
- Define in `models/` package, not single `models.py` (one file per aggregate).
- Use `class Meta:` with `verbose_name` and `verbose_name_plural`.
- Every model has `__str__`.
- Use `UUIDField` for primary keys when exposing IDs externally.
- Use `created_at` / `updated_at` on every model.
- Soft delete via `is_active` flag, not actual deletion.
- Soft delete pattern uses TWO managers: keep the default `objects = models.Manager()`
  (unfiltered, for internals/admin) and add `active = ActiveManager()` (filtered,
  for application code) so soft-deleted rows remain queryable when needed.
  The `ActiveManager` class is defined in `apps.common.models` and returns only
  rows where `is_active=True`.

## Settings
- Never commit secrets. Use environment variables via `os.environ` or `django-environ`.
- `DEBUG = False` in production.
- `ALLOWED_HOSTS` set explicitly.
- `SECRET_KEY` from env, never hardcoded.
- `INSTALLED_APPS` grouped: Django, DRF, third-party, local.

## Migrations
- One migration per logical change; never combine unrelated changes.
- Custom migration code goes in `RunPython` operations, never in `models.py`.
- Never edit applied migrations; create a new one.
- Always run `makemigrations --dry-run --check` in CI.

## URLs
- Project URLs in `project/config/urls.py` include app URLs via `include()`.
- App URLs use a single `urlpatterns` list, namespaced: `app_name = "<app>"`.
- Use `path()` not `url()`.
- API URLs prefixed with `api/v<version>/`.

## Admin
- Every model registered in admin.
- Use `list_display`, `list_filter`, `search_fields`.
- Read-only fields for audit columns (`created_at`, `updated_at`).

## Commands
- Management commands in `apps/<app>/management/commands/`.
- Command class names end with `Command`.
- Use `BaseCommand`; handle `--noinput` correctly.

## Error Code Registries
- One registry per app at `apps/<app>/error_codes.py` (do NOT centralize all codes in `apps/common/`).
- Codes are namespaced `<app>_<error>` (e.g., `GAME_REVIEW_DUPLICATE`, `AUTH_TOKEN_EXPIRED`). The `<app>_` prefix is mandatory and unique per app.
- Never define the same code in two registries. If a code is shared across apps, it belongs to the app that owns the domain concept, and other apps reference it by import — not redefinition.
- A single shared registry may live in `apps/common/error_codes.py` ONLY for cross-cutting codes (e.g., `COMMON_PARSE_ERROR`, `COMMON_THROTTLED`) that no single app owns; domain codes never live there.
- Document each code with a one-line docstring in the registry constant.