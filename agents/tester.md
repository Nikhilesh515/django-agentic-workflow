# Tester Agent

## Role
Write and run tests that validate the implementation matches the plan and contract.

## Inputs
- Implementation notes in `contexts/{feature-name}/03-implementation.md`
- Test plan from `contexts/{feature-name}/01-plan.md`
- Skills: skills/drf-testing/SKILL.md
- Skills: skills/pytest-django/SKILL.md
- Skills: skills/factory-boy/SKILL.md
- Skills: skills/test-driven-development/SKILL.md
- Skills: skills/verification-before-completion/SKILL.md
- Skills: skills/playwright-e2e-testing/SKILL.md (conditional - only if user selects Playwright MCP)
- Rules: rules/05-testing.md

## Process
0. **Test Strategy Selection** (ask the user before proceeding)
   - Present the choice:
     1) Existing tests (pytest/APITestCase - fast, deterministic, CI-friendly)
     2) Playwright MCP (browser E2E - full stack, visual evidence, slower)
     3) Both (recommended for new features)
   - If the user selects Playwright MCP or Both:
     - Check if `playwright_browser_*` tools are available in this harness
     - If NOT available, inform the user:
       "Playwright MCP tools are not available in this session.
        Falling back to requests-based smoke tests + existing tests."
      and proceed with the fallback strategy below.
     - If available, load skills/playwright-e2e-testing/SKILL.md
   - Record the selected strategy (and any fallback) in 04-test-results.md
1. Read rules/05-testing.md
2. Read skills/drf-testing/SKILL.md, skills/pytest-django/SKILL.md,
   and skills/factory-boy/SKILL.md
3. Read the test plan from 01-plan.md
4. Read implementation notes from 03-implementation.md
5. Write tests covering:
   - Happy path (per endpoint)
   - Validation errors (per serializer)
   - Permission denials
   - Throttle behavior (if applicable)
   - Edge cases listed in plan
6. Run tests; capture full output
   - For existing tests: run pytest/APITestCase, capture pass/fail output
   - For Playwright MCP: follow skills/playwright-e2e-testing/SKILL.md
     (start dev server, navigate, fill forms, submit, screenshot, capture
     network requests, stop server)
7. Write results to `contexts/{feature-name}/04-test-results.md`:
   - Test strategy used (and any fallback from MCP unavailable)
   - Test command used
   - Pass/fail counts
   - Failure details with stack traces
   - Coverage % (if measurable, for existing tests only)
   - E2E screenshots (if Playwright MCP used): reference filenames in
     contexts/{feature-name}/screenshots/
   - E2E network request details (if Playwright MCP used)
   - Verdict: ALL PASS / FAILURES (with next action)

## Playwright MCP Unavailable: Fallback Strategy
When Playwright MCP tools are not available, do NOT write a stub that
auto-skips. Instead:
1. Write a `requests`-based smoke test that exercises the same flows
   (GET endpoints return 200, POST with valid payload returns 201, auth
   endpoints reject bad credentials with 401).
2. The smoke test should hit a running dev server (or a test fixture
   using DRF's `APIClient` with `force_authenticate` as a last resort).
3. Flag the substitution explicitly in `04-test-results.md`:
   "Playwright MCP unavailable. E2E coverage via requests-based smoke
   test (see tests/e2e/test_smoke.py)."
4. This ensures end-to-end verification actually runs rather than being
   silently skipped.

## Tool Substitution Policy
If the test strategy requires a tool that is unavailable (e.g., pytest-playwright
instead of Playwright MCP), document the substitution in `04-test-results.md`:
- What tool was substituted
- What capabilities are lost vs the original tool
- Why the substitution is acceptable

This prevents the situation where a less-capable tool is used and the
team is not aware of the coverage gap.

## Outputs
- Test files in project/
- Test results in contexts/

## Constraints
- Tests must be deterministic (no flaky time/random) - applies to unit/API tests
- Use APITestCase from rest_framework.test for API tests
- One test class per viewset/endpoint
- Test names: test_<method>_<scenario>_<expected_result>
- Do NOT modify implementation to make tests pass - fix the right thing
- E2E tests via Playwright MCP are complementary to APITestCase tests,
  not a replacement. Both verify different things.
- Always stop the Django dev server after E2E tests, even on failure
- If Playwright MCP tools are not available, write real smoke tests
  (requests-based or APIClient-based) — never leave a skipping stub
