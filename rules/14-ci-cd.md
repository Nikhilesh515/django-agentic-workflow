# CI/CD Rules

## Pipeline Stages
- Every PR runs: lint -> type check -> test -> coverage -> security scan.
- Merge to `develop` runs: full test suite -> build -> deploy to staging.
- Tag on `main` runs: full test suite -> build -> deploy to production.
- Never skip a stage via manual override unless explicitly approved.

## CI Commands (minimum)
```bash
# Lint + format check
ruff check .
ruff format --check .

# Type check
mypy project/

# Tests with coverage
pytest --cov=project/apps --cov-report=term-missing --cov-fail-under=80

# Migration check
python manage.py makemigrations --dry-run --check

# Security scan
detect-secrets scan
```
- All commands must exit 0 for the pipeline to pass.
- Run `pre-commit run --all-files` as the first stage (catches issues early).
- See `rules/08-git.md:38-43` for the pre-commit hook set.

## Coverage Gates
- Minimum 80% line coverage per app (see `rules/05-testing.md:4`).
- 100% coverage for permission classes and serializers (see `rules/05-testing.md:5`).
- Coverage reported per PR; decreases require justification in the PR description.
- Branch coverage preferred over line coverage when the runner supports it.

## Security Scanning
- `detect-secrets` on every push (blocks on new secrets).
- `bandit` or `semgrep` for Python security linting.
- `pip-audit` or `safety` for dependency vulnerability scanning.
- Container image scan (Trivy, Grype) if using Docker.
- Never merge a PR with a critical/high unpatched vulnerability.

## Build
- Build artifacts are immutable and versioned (commit SHA or semver tag).
- Build once, deploy the same artifact to staging and production.
- Never rebuild for production — promote the staging artifact.
- Build artifacts include: compiled code, migrations, static files, dependencies.
- For Docker: tag images with both the commit SHA and the semantic version (if tagged).

## Deployment
- Deploy to staging automatically on merge to `develop`.
- Deploy to production on tag push (manual gate) or approved release PR.
- Use blue/green or rolling deployments (zero downtime).
- Run migrations as a pre-deploy step (before the new code serves traffic).
- See `rules/12-database-transactions.md` for migration safety patterns.

## Migration Strategy in CI/CD
- Run `makemigrations --dry-run --check` in CI to catch uncommitted migrations.
- Run `migrate` in the deploy pipeline before switching traffic to the new version.
- For destructive migrations (column drops, table drops): use a multi-deploy strategy:
  1. Deploy code that stops using the field (still present in DB).
  2. Deploy the migration that removes the field.
- Never run a destructive migration and new code in the same deploy.
- See `skills/data-migrations/SKILL.md` for patterns.

## Environment Promotion
- Environments: `dev` -> `staging` -> `production`.
- Each environment has its own settings module (see `rules/01-django-core.md:8`).
- Each environment has its own secrets (never share production secrets with staging).
- Configuration via environment variables (see `rules/01-django-core.md:29`).
- Never hardcode environment-specific values in settings.

## Deploy Gates
- All CI checks green.
- Code review approved (see `rules/08-git.md:28`).
- Coverage threshold met.
- Security scan clean.
- Migration plan reviewed (for schema changes).
- For production: manual approval (tag push or release PR).

## Rollback
- Every deploy must have a documented rollback procedure.
- For app code: redeploy the previous artifact.
- For migrations: write a reverse migration for every schema migration.
- Test rollback in staging before relying on it in production.
- Never rely on "we'll just revert the commit" — migrations may not be reversible by revert alone.

## Health Checks
- `/health/` endpoint: returns 200 if the app is running (liveness).
- `/readiness/` endpoint: returns 200 if the app can serve traffic (checks DB, cache, queue).
- Both endpoints exempt from auth and throttling (see `rules/04-security.md:5`).
- Load balancer routes traffic only when readiness returns 200.

## Observability in CI/CD
- Pipeline duration tracked per stage.
- Deploy events logged (who, what, when, which commit, which environment).
- Post-deploy: run smoke tests against the live environment.
- Alert on deploy failures and rollback events.

## Never
- Never deploy on Friday afternoon (no deploys after 3pm local on Fri, unless hotfix).
- Never skip tests in CI ("just this once").
- Never deploy with failing migrations.
- Never reuse a production secret in staging or dev.
- Never deploy without a rollback plan.
- Never force-push to `main` or `develop` (see `rules/08-git.md:33`).
