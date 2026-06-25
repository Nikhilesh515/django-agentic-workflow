# Pre-Deploy Checklist

Run this before deploying to production.

- [ ] Release branch cut from develop
- [ ] Version bumped in pyproject.toml / setup.py
- [ ] CHANGELOG updated
- [ ] Migrations are forward-compatible
- [ ] No new env vars without documentation
- [ ] Feature flags configured (if applicable)
- [ ] Rollback plan documented
- [ ] Database backup taken
- [ ] Static files collected
- [ ] Dependencies pinned in requirements
- [ ] Smoke test plan ready
- [ ] Monitoring/alerting in place