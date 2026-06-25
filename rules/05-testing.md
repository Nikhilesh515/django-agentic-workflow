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

## E2E Testing (Playwright MCP)
- E2E tests COMPLEMENT (not replace) unit and API tests
- Use Playwright MCP for: full-stack smoke tests, auth flow verification,
  visual evidence (screenshots), browsable API UI testing, full CRUD cycle
- Prerequisites: Django dev server running (tester agent starts/stops it)
- The tester agent asks the user which test strategy to use:
  1) Existing tests (pytest/APITestCase)
  2) Playwright MCP (browser E2E)
  3) Both
- If Playwright MCP tools are not available in the harness, inform the
  user and fall back to existing tests only - never crash the test run
- E2E test results (screenshots, network requests) go in
  `contexts/{feature-name}/04-test-results.md` alongside unit test results
- Screenshots saved to `contexts/{feature-name}/screenshots/`
- E2E tests verify the full stack (server, middleware, auth, serializer,
  view, URL routing, database) - they are less isolated than unit tests
  but catch integration issues unit tests miss
- E2E tests are NOT a substitute for the 80% coverage requirement (rules/05-testing.md:4);
  coverage is measured by unit/API tests only