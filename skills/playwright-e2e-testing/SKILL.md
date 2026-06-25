# Skill: Playwright E2E Testing (MCP)

## When to Load
- When the user selects "Playwright MCP" or "Both" in the tester agent's
  test strategy selection step.
- For full-stack smoke testing of a running Django/DRF application.
- When visual evidence (screenshots) of test runs is required.
- Do NOT load for: unit tests, serializer validation tests, model method
  tests (use `skills/drf-testing/SKILL.md` and `skills/pytest-django/SKILL.md`).
- Do NOT load if Playwright MCP tools are not available in the harness
  (the tester agent detects this and falls back to existing tests).

## Core Idea

E2E tests via Playwright MCP complement (not replace) unit and API tests.
The AI drives a real browser through the DRF browsable API UI, fills
forms, submits, verifies responses, captures network requests, and takes
screenshots as evidence. This validates the full stack: server, middleware,
auth, serializer, view, URL routing, database — all wired together.

**E2E tests verify the system works end-to-end. Unit tests verify each
part works in isolation. Both are needed.**

## Prerequisites

### 1. Playwright MCP Tools Available

Before loading this skill, the tester agent MUST verify that Playwright
MCP tools are available in the current harness. Look for tools named
`playwright_browser_*` (navigate, click, fill_form, take_screenshot,
snapshot, network_requests, etc.).

**If the tools are NOT available:** inform the user and do NOT load this
skill. Fall back to existing tests only.

```
"Playwright MCP tools are not available in this session.
Falling back to existing tests (pytest/APITestCase) only.
To enable Playwright MCP testing, configure the Playwright MCP server
in your harness configuration."
```

### 2. Django Dev Server Running

E2E tests need a live server. The tester agent handles the full server
lifecycle:

```bash
# Start the server in the background (do NOT block the session)
python manage.py runserver 0.0.0.0:8000 --noreload &
SERVER_PID=$!

# Wait for the server to be reachable (max 10 seconds)
for i in $(seq 1 10); do
    if curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/health/ | grep -q "200"; then
        break
    fi
    sleep 1
done

# After tests: stop the server
kill $SERVER_PID 2>/dev/null
```

- Use `--noreload` to prevent the autoreloader from spawning child
  processes that are hard to kill.
- Always stop the server in a `finally`-style block, even if tests fail.
- Verify the server is reachable BEFORE attempting browser navigation.
- If the server fails to start: report the error, skip E2E tests, do NOT
  crash the test run.

## Key Patterns

### Navigate to the DRF Browsable API

```
[playwright_browser_navigate]
url: http://localhost:8000/api/v1/<resource>/
```

The DRF browsable API renders an HTML UI at each endpoint. This is what
the browser will see — a form-based interface for CRUD operations.

### Take a Page Snapshot (see what the browser sees)

```
[playwright_browser_snapshot]
```

The snapshot returns the accessibility tree — the AI can see the page
structure (forms, buttons, links, inputs) without a screenshot. Use this
to identify form fields and submit buttons.

### Take a Screenshot (visual evidence)

```
[playwright_browser_take_screenshot]
type: png
filename: contexts/{feature-name}/screenshots/01-list-view.png
```

- Save screenshots to `contexts/{feature-name}/screenshots/` with
  numbered names matching the test scenario.
- Screenshots are the primary evidence for E2E test results.
- Reference them in `04-test-results.md` by filename.

### Fill and Submit a Create Form

```
[playwright_browser_snapshot]
-> identify the form fields and submit button

[playwright_browser_fill_form]
fields:
  - target: <selector for "name" input>, name: "Name", type: textbox, value: "Test Item"
  - target: <selector for "description" input>, name: "Description", type: textbox, value: "A test item"
  - target: <selector for "is_active" checkbox>, name: "Is Active", type: checkbox, value: true

[playwright_browser_click]
target: <selector for the POST/Submit button>
element: "Submit button"
```

### Verify the Response

After submitting, take a snapshot to see the result:

```
[playwright_browser_snapshot]
```

The DRF browsable API shows the response inline — the AI can verify:
- The response status (200, 201, 400, 401, 403, 404)
- The response body (rendered JSON in the page)
- Error messages (for validation errors)

### Capture Network Requests (precise API contract verification)

```
[playwright_browser_network_requests]
filter: /api/v1/.*
```

This returns all API calls made during the session. For each request:
- Method (GET, POST, PUT, PATCH, DELETE)
- URL
- Status code
- Response headers
- Response body

Use `playwright_browser_network_request` with an index to get full
details of a specific request (headers, body).

This is the precise way to verify the API contract — the snapshot shows
the rendered UI, the network request shows the raw HTTP exchange.

### Test Authentication Flows

```
# 1. Navigate to login endpoint
[playwright_browser_navigate]
url: http://localhost:8000/api/v1/auth/login/

# 2. Fill the login form
[playwright_browser_fill_form]
fields:
  - target: <email input>, name: "Email", type: textbox, value: "test@example.com"
  - target: <password input>, name: "Password", type: textbox, value: "TestPass123!"

# 3. Submit
[playwright_browser_click]
target: <submit button>

# 4. Capture the token from the response
[playwright_browser_network_requests]
-> find the login POST request, read the response body for the JWT token
```

### Test Permission Paths

| Scenario | How to test | Expected |
|---|---|---|
| Anonymous access | Navigate without logging in | 401 Unauthorized |
| Authenticated but not owner | Log in as user A, try to access user B's resource | 403 Forbidden |
| Owner access | Log in as user A, access user A's resource | 200 OK |
| Admin access | Log in as admin, access any resource | 200 OK |

### Test the Full CRUD Cycle

```
1. POST   /api/v1/<resource>/     -> create (201)
2. GET    /api/v1/<resource>/     -> list (200, contains the created item)
3. GET    /api/v1/<resource>/{id}/ -> retrieve (200)
4. PUT    /api/v1/<resource>/{id}/ -> update (200)
5. PATCH  /api/v1/<resource>/{id}/ -> partial update (200)
6. DELETE /api/v1/<resource>/{id}/ -> delete (204)
7. GET    /api/v1/<resource>/{id}/ -> confirm deleted (404)
```

For each step: navigate, snapshot, act, snapshot, screenshot, capture
network request.

## Test Results Format

E2E test results go into `04-test-results.md` alongside the unit test
results. Structure:

```markdown
## E2E Test Results (Playwright MCP)

### Strategy
Selected by user: Playwright MCP (or Both)
MCP tools available: yes
Server: started at http://localhost:8000, stopped after tests

### Scenarios

#### 1. List resources (anonymous)
- URL: GET http://localhost:8000/api/v1/<resource>/
- Status: 401
- Screenshot: screenshots/01-anonymous-list.png
- Network request #1: GET /api/v1/<resource>/ -> 401
- Verdict: PASS

#### 2. Create resource (authenticated)
- URL: POST http://localhost:8000/api/v1/<resource>/
- Status: 201
- Screenshot: screenshots/02-create.png
- Network request #3: POST /api/v1/<resource>/ -> 201
- Response body: {"id": "...", "name": "Test Item", ...}
- Verdict: PASS

#### 3. Retrieve resource (owner)
- URL: GET http://localhost:8000/api/v1/<resource>/{id}/
- Status: 200
- Screenshot: screenshots/03-retrieve.png
- Network request #5: GET /api/v1/<resource>/{id}/ -> 200
- Verdict: PASS

### Summary
- Scenarios: 7
- Passed: 7
- Failed: 0
- Screenshots: 7
- Verdict: ALL PASS
```

## Server Lifecycle Safety

- Always start the server BEFORE navigating, and stop it AFTER tests.
- If a test fails mid-run, still stop the server (use a finally block or
  trap).
- If the server is already running (port 8000 in use), do NOT start
  another — use the existing one, but note that the agent does not own
  its lifecycle.
- If the server fails to start: report the error, skip E2E tests, still
  run unit tests, and note the E2E skip in `04-test-results.md`.

## Common Pitfalls

| Pitfall | Fix |
|---|---|
| Server not started before navigation | Start server first, verify reachability, then navigate |
| Server left running after tests | Always stop in a finally block |
| Navigating to a URL that doesn't exist yet | Check `project/config/urls.py` for the correct route first |
| Browser session state leaking between tests | Navigate to a clean URL between scenarios; don't rely on prior page state |
| Screenshot directory doesn't exist | Create `contexts/{feature-name}/screenshots/` before saving |
| MCP tools not available but skill loaded | The tester agent checks availability BEFORE loading this skill |
| Server uses a different port | Check `project/config/settings/` for the configured port; default is 8000 |
| Autoreloader spawns unkillable child processes | Use `--noreload` flag |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| E2E browser testing | No prior equivalent — the workspace had only APITestCase/pytest tests |
| Test strategy choice | New — the tester agent now asks the user which strategy to use |
| Visual evidence | New — screenshots in `contexts/{feature-name}/screenshots/` |
| Full-stack validation | Complements `skills/drf-testing/SKILL.md` (unit-level) and `skills/pytest-django/SKILL.md` (test runner) |

This skill is advisory. E2E tests complement unit tests; they do not
replace them. The tester agent runs both if the user selects "Both".

## Checklist
- [ ] Playwright MCP tools availability verified before loading this skill
- [ ] Django dev server started with `--noreload` in background
- [ ] Server reachability confirmed (curl /health/ or /api/v1/)
- [ ] Screenshot directory created: `contexts/{feature-name}/screenshots/`
- [ ] Each scenario: navigate -> snapshot -> act -> snapshot -> screenshot
- [ ] Network requests captured for each API call
- [ ] Permission paths tested (anonymous 401, unauthorized 403, owner 200)
- [ ] Full CRUD cycle tested (POST, GET list, GET detail, PUT, PATCH, DELETE, GET 404)
- [ ] Screenshots referenced in `04-test-results.md` by filename
- [ ] Network request details (method, URL, status, body) recorded in results
- [ ] Server stopped after tests (even on failure)
- [ ] E2E results summary includes pass/fail counts and verdict
