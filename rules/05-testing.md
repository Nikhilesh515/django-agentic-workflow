# Testing Rules

## Coverage
- Minimum 80% line coverage per app.
- 100% coverage for permission classes and serializers (they're contracts).
- New code without tests is not mergeable.

## Test Types
- Unit tests: model methods, utility functions, serializer validation.
- API tests: each endpoint, each status code, each permission path.
- Integration tests: multi-step workflows (signup -> login -> use token).
- Permission tests: confirm forbidden users get 403, anonymous get 401.

## Structure
- `apps/<app>/tests/` package mirroring the app structure.
- One test file per source file (`test_models.py`, `test_serializers.py`, etc.).
- Test classes: `Test<ModelName>` or `Test<EndpointName>`.
- Test methods: `test_<action>_<scenario>_<expected_result>`.

## DRF Testing
- Use `rest_framework.test.APITestCase`.
- Use `APIClient` for HTTP calls.
- Use `force_authenticate(user=...)` to skip auth setup.
- Test factories: `factory_boy` with `Faker`.

## Database
- Use `pytest-django` or Django's `TestCase` (transactions).
- Test DB separate from dev DB.
- Use fixtures or factories, not raw SQL inserts in tests.

## Determinism
- No `time.sleep` - use `freezegun` or mock `timezone.now()`.
- No random data without seeded RNG.
- No dependency on external services - mock them.
- No test that depends on another test's state.

## What to Test
For every endpoint:
- 200/201 happy path with valid input
- 400 with each invalid input
- 401 anonymous
- 403 authenticated but unauthorized
- 404 not found
- 409 conflict (if applicable)

For every serializer:
- Valid input passes
- Each field's invalid input fails with correct error code
- Object-level validation logic