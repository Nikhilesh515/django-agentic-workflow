# Pre-Implementation Checklist

Run this before declaring implementation complete.

## Plan Adherence
- [ ] All files in plan's "New files" section are created
- [ ] All files in plan's "Affected files" section are modified as specified
- [ ] Deviations from plan are documented in 03-implementation.md with justification

## Code Quality
- [ ] No comments added unless explicitly required by plan
- [ ] No commented-out code
- [ ] No debug `print()` statements
- [ ] No TODO without ticket reference
- [ ] All public functions have type hints
- [ ] All public functions/classes have docstrings
- [ ] Naming follows rules/07-naming.md

## Django
- [ ] Models have `__str__` and `Meta.verbose_name`
- [ ] Migrations generated and reviewed
- [ ] Admin registered for new models
- [ ] Apps in INSTALLED_APPS

## DRF
- [ ] ViewSet/APIView choice matches rules/02-drf-standards.md
- [ ] `Meta.fields` explicit (not `__all__`)
- [ ] `read_only_fields` set
- [ ] `permission_classes` set explicitly
- [ ] `queryset` uses `select_related` / `prefetch_related`

## Security
- [ ] No secrets in code
- [ ] All inputs validated via serializer
- [ ] No raw SQL
- [ ] Throttle applied to sensitive endpoints

## Logging (rules/10)
- [ ] No `print()` statements (use `logger`)
- [ ] Logger per app: `logging.getLogger("apps.<app>")`
- [ ] No secrets or PII logged

## Error Handling (rules/11)
- [ ] Domain exceptions used (not raw `Exception`)
- [ ] Error codes registered in `apps/<app>/error_codes.py`
- [ ] Error response shape matches `rules/11-error-handling.md`

## Transactions (rules/12)
- [ ] Multi-write operations use `transaction.atomic()`
- [ ] External calls via `transaction.on_commit()` (not inline)
- [ ] Race conditions addressed (`select_for_update` or `F()` expressions)

## API Design (rules/13)
- [ ] Correct HTTP status codes for each response
- [ ] List endpoints paginated
- [ ] URL paths use plural nouns, kebab-case

## Testing
- [ ] Test file created/updated
- [ ] Tests will be run by tester agent
- [ ] Regression tests added if fixing a bug