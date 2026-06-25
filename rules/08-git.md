# Git Workflow

## Branches
- `main` - production-ready, protected.
- `develop` - integration branch.
- `feature/<ticket>-<desc>` from develop.
- `bugfix/<ticket>-<desc>` from develop.
- `hotfix/<ticket>-<desc>` from main.
- `release/<version>` from develop.

## Commits (Conventional Commits)
- `feat:` new feature
- `fix:` bug fix
- `refactor:` no behavior change
- `test:` test-only changes
- `docs:` documentation only
- `chore:` tooling, deps, config
- `perf:` performance improvement
- `style:` formatting only

Body explains WHY, not WHAT. Footer references ticket: `Closes JIRA-123`.

## Workflow
1. Branch from develop.
2. Commits are atomic (one logical change).
3. Push and open PR.
4. CI must pass (lint, type check, tests, coverage).
5. Code review approval required (1+ reviewer for non-main, 2+ for main).
6. Squash-merge to develop.
7. Release branch cuts -> PR to main -> tag -> deploy.

## Safety
- Never force-push to main/develop.
- Never commit secrets.
- Never commit large binaries.
- `.gitignore` covers: venv, __pycache__, .env, db.sqlite3, media/, staticfiles/.

## Pre-commit Hooks
- `ruff` (lint + format)
- `mypy` (type check)
- `django-stubs` for Django types
- `detect-secrets` for secret scanning
- Run `pre-commit run --all-files` before pushing.