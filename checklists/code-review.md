# Code Review Checklist

## Correctness
- [ ] Code does what the plan says
- [ ] Edge cases handled
- [ ] Error paths return appropriate status codes
- [ ] No silent failures

## Security
- [ ] Authentication enforced where required
- [ ] Object-level permissions checked
- [ ] No secrets in code or logs
- [ ] Input validated via serializer
- [ ] No raw SQL or string interpolation

## Performance
- [ ] No N+1 queries (use `select_related`/`prefetch_related`)
- [ ] Pagination on list endpoints
- [ ] No unbounded querysets
- [ ] Caching where appropriate

## DRF Standards
- [ ] ViewSet vs APIView choice is correct
- [ ] Serializer split (read/write/detail) where needed
- [ ] Permissions explicit, not relying on defaults
- [ ] Throttling on sensitive endpoints

## Logging & Observability (rules/10)
- [ ] No `print()` in production code
- [ ] Logger per app: `logging.getLogger("apps.<app>")`
- [ ] Correlation ID (`request_id`) on request-scoped logs
- [ ] No secrets/PII in logs (passwords, tokens, full emails)
- [ ] 5xx logged at ERROR with traceback; 4xx at INFO/WARNING
- [ ] Celery tasks log start, success, failure, retry

## Error Handling (rules/11)
- [ ] Domain exceptions raised, not raw `Exception`/`ValueError`
- [ ] Custom DRF exception handler configured
- [ ] Error response shape consistent (`error.code`, `error.message`, `error.details`)
- [ ] Error codes namespaced and documented
- [ ] 404 (not 403) when resource existence should be hidden
- [ ] No stack traces or internal paths leaked to client

## Transaction Safety (rules/12)
- [ ] Multi-write operations wrapped in `transaction.atomic()`
- [ ] No external service calls inside atomic blocks (use `on_commit`)
- [ ] `select_for_update()` used for race-prone read-modify-write
- [ ] No long-running transactions (no sleeps, network, or large loops in atomic)
- [ ] Celery tasks dispatched via `transaction.on_commit()`

## API Design (rules/13)
- [ ] HTTP method semantics correct (GET = safe, PUT/DELETE = idempotent)
- [ ] Status codes correct (201 for create, 204 for no-body delete, 409 for conflict)
- [ ] Pagination on list endpoints
- [ ] Bulk endpoints have max items limit
- [ ] No verbs in URL paths (methods are verbs)
- [ ] Idempotency key support for POST creates (if applicable)

## CI/CD (rules/14)
- [ ] `makemigrations --dry-run --check` passes (no uncommitted migrations)
- [ ] No new dependencies without justification
- [ ] Destructive migrations use multi-deploy strategy (if applicable)

## Readability
- [ ] Function size < 20 lines
- [ ] Class size reasonable
- [ ] Naming follows rules/07-naming.md
- [ ] No comments explaining "what"

## Testing
- [ ] Tests exist and pass
- [ ] Permission paths tested
- [ ] Validation paths tested
- [ ] Edge cases from plan tested

## Final
- [ ] No leftover debug code
- [ ] No new dependencies without justification
- [ ] Documentation updated