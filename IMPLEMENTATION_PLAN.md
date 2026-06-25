# Agentic Workflow Workspace — Implementation Plan

## Overview

Build an agentic workflow workspace for a Django REST Framework project, compatible with both **Claude Code** and **opencode**. The workspace contains role-based agents, always-on rules, DRF-specific skills, and a sequential orchestrator that chains them.

**Key decisions (locked):**
- Handoff mechanism: **file-based contexts** in `contexts/`
- Rule enforcement: **advisory with checklists**
- Agent granularity: **8 agents (7 role-based + 1 orchestrator)**
- Django project location: **inside workspace as `project/`** (left empty for user to populate)
- Content depth: **full production-ready**
- Bootstrap: **this plan will be executed by an implementing AI**

---

## Final Folder Structure

```
dms-workspace/
│
├── .claude/
│   ├── settings.json
│   └── commands/
│       ├── plan.md
│       ├── review.md
│       ├── implement.md
│       ├── test.md
│       ├── debug.md
│       ├── refactor.md
│       ├── document.md
│       └── full-cycle.md
│
├── .opencode/
│   └── command/
│       ├── plan.md
│       ├── review.md
│       ├── implement.md
│       ├── test.md
│       ├── debug.md
│       ├── refactor.md
│       ├── document.md
│       └── full-cycle.md
│
├── agents/
│   ├── planner.md
│   ├── reviewer.md
│   ├── implementer.md
│   ├── tester.md
│   ├── debugger.md
│   ├── refactorer.md
│   ├── documenter.md
│   └── orchestrator.md
│
├── skills/
│   ├── django-models/SKILL.md
│   ├── drf-serializers/SKILL.md
│   ├── drf-viewsets/SKILL.md
│   ├── drf-permissions/SKILL.md
│   ├── drf-auth/SKILL.md
│   ├── drf-testing/SKILL.md
│   ├── drf-pagination/SKILL.md
│   ├── drf-throttling/SKILL.md
│   ├── celery-tasks/SKILL.md
│   └── git-workflow/SKILL.md
│
├── rules/
│   ├── 00-global.md
│   ├── 01-django-core.md
│   ├── 02-drf-standards.md
│   ├── 03-clean-code.md
│   ├── 04-security.md
│   ├── 05-testing.md
│   ├── 06-performance.md
│   ├── 07-naming.md
│   ├── 08-git.md
│   └── 09-documentation.md
│
├── contexts/
│   ├── README.md
│   └── .gitkeep
│
├── workflows/
│   ├── full-development.md
│   ├── feature-addition.md
│   ├── bug-fix.md
│   ├── refactor.md
│   └── hotfix.md
│
├── templates/
│   ├── model.py.template
│   ├── serializer.py.template
│   ├── viewset.py.template
│   ├── permission.py.template
│   ├── test.py.template
│   ├── urls.py.template
│   ├── admin.py.template
│   ├── celery-task.py.template
│   └── management-command.py.template
│
├── checklists/
│   ├── pre-implementation.md
│   ├── pre-commit.md
│   ├── pre-merge.md
│   ├── pre-deploy.md
│   └── code-review.md
│
├── examples/
│   ├── good-model.py
│   ├── good-viewset.py
│   ├── good-serializer.py
│   ├── good-test.py
│   └── good-permission.py
│
├── project/                          # EMPTY - user populates
│   └── .gitkeep
│
├── AGENTS.md
├── CLAUDE.md
├── README.md
└── .gitignore
```

---

## File Contents Specification

### Root Files

#### `AGENTS.md`
The master entry. Read by ANY tool at session start. Contents:

```markdown
# AGENTS.md — Master Agent Registry

You are operating inside an agentic workflow workspace for a Django REST Framework project. Before any task, you MUST read all files in `rules/` in numerical order.

## Agent Registry
| Agent | Purpose | Invoke via |
|---|---|---|
| planner | Create implementation plan | /plan or agents/planner.md |
| reviewer | Review code or plan | /review or agents/reviewer.md |
| implementer | Write code from approved plan | /implement or agents/implementer.md |
| tester | Write/run tests | /test or agents/tester.md |
| debugger | Diagnose and fix issues | /debug or agents/debugger.md |
| refactorer | Improve existing code | /refactor or agents/refactorer.md |
| documenter | Update docs and docstrings | /document or agents/documenter.md |
| orchestrator | Run multi-agent pipeline | /full-cycle or agents/orchestrator.md |

## Workflows
- Full development: workflows/full-development.md
- Bug fix: workflows/bug-fix.md
- Hotfix: workflows/hotfix.md
- Refactor: workflows/refactor.md

## Context Handoff
All multi-agent runs use `contexts/{feature-name}/` with numbered files (01-plan.md, 02-review-of-plan.md, 03-implementation.md, 04-test-results.md, 05-final-review.md, 06-documentation.md).

## Always-On Rules
Read in order: rules/00-global.md → rules/14-ci-cd.md

## Skills (load on-demand)
- Working on models → skills/django-models/SKILL.md
- Working on serializers → skills/drf-serializers/SKILL.md
- Working on views/endpoints → skills/drf-viewsets/SKILL.md
- Working on permissions → skills/drf-permissions/SKILL.md
- Working on auth → skills/drf-auth/SKILL.md
- Writing tests → skills/drf-testing/SKILL.md
- Pagination concerns → skills/drf-pagination/SKILL.md
- Rate limiting → skills/drf-throttling/SKILL.md
- Async tasks → skills/celery-tasks/SKILL.md
- Git operations → skills/git-workflow/SKILL.md
```

#### `CLAUDE.md`
```markdown
# CLAUDE.md

This workspace uses an agentic workflow system. Read `AGENTS.md` first for the full registry.

## Claude Code Specifics
- Slash commands are in `.claude/commands/`
- Each command file delegates to the corresponding `agents/*.md`
- The orchestrator slash command is `/full-cycle`
- Use `contexts/` for inter-agent handoff
- All rules in `rules/` apply equally to Claude

## Quick Start
- `/plan <task>` — get an implementation plan
- `/full-cycle <task>` — run plan → review → implement → test → review
- `/review` — review current changes
```

#### `README.md`
Project-level documentation explaining the workspace, how to use each agent, and how to extend it.

#### `.gitignore`
```
# Python
__pycache__/
*.py[cod]
*.egg-info/
.venv/
.env

# Django
db.sqlite3
media/
staticfiles/

# IDE
.vscode/
.idea/

# Contexts (transient)
contexts/*/
!contexts/.gitkeep
!contexts/README.md

# Project (user-managed)
project/.venv/
project/**/__pycache__/
```

---

### `.claude/settings.json`
```json
{
  "permissions": {
    "allow": [
      "Read(./rules/**)",
      "Read(./agents/**)",
      "Read(./skills/**)",
      "Read(./workflows/**)",
      "Read(./checklists/**)",
      "Read(./templates/**)",
      "Read(./examples/**)",
      "Read(./contexts/**)",
      "Read(./AGENTS.md)",
      "Read(./CLAUDE.md)"
    ]
  }
}
```

### `.claude/commands/plan.md`
```markdown
Run the planner agent on the user's request.

1. Read rules/00-global.md through rules/14-ci-cd.md
2. Read agents/planner.md
3. Execute planner process on the user's request
4. Write output to contexts/{feature-name}/01-plan.md
5. Report summary to user
```

### `.claude/commands/review.md`
```markdown
Run the reviewer agent.

1. Read rules/00-global.md through rules/14-ci-cd.md
2. Read agents/reviewer.md
3. Read checklists/code-review.md
4. Determine review target (code diff, plan, or specific file)
5. Execute review and write report to contexts/{feature-name}/05-final-review.md
```

### `.claude/commands/implement.md`
```markdown
Run the implementer agent.

1. Read rules/00-global.md through rules/14-ci-cd.md
2. Read agents/implementer.md
3. Read templates/ for relevant file types
4. Read examples/ for reference patterns
5. Check for approved plan in contexts/{feature-name}/01-plan.md
6. Implement and verify against checklists/pre-implementation.md
```

### `.claude/commands/test.md`
```markdown
Run the tester agent.

1. Read rules/05-testing.md
2. Read skills/drf-testing/SKILL.md
3. Read agents/tester.md
4. Execute test plan and write to contexts/{feature-name}/04-test-results.md
```

### `.claude/commands/debug.md`
```markdown
Run the debugger agent.

1. Read rules/00-global.md through rules/14-ci-cd.md
2. Read agents/debugger.md
3. Diagnose issue, propose fix, write to contexts/{feature-name}/01-diagnosis.md
```

### `.claude/commands/refactor.md`
```markdown
Run the refactorer agent.

1. Read rules/00-global.md through rules/14-ci-cd.md
2. Read agents/refactorer.md
3. Apply refactoring without changing behavior
4. Verify tests still pass
```

### `.claude/commands/document.md`
```markdown
Run the documenter agent.

1. Read rules/09-documentation.md
2. Read agents/documenter.md
3. Update docstrings, README sections, OpenAPI schema
```

### `.claude/commands/full-cycle.md`
```markdown
Run the orchestrator with the full-development workflow.

1. Read agents/orchestrator.md
2. Read workflows/full-development.md
3. Execute: planner → reviewer (plan) → implementer → tester → reviewer (code) → documenter
4. Use contexts/{feature-name}/ for handoff
5. Report final summary
```

### `.opencode/command/*.md`
Mirror each `.claude/commands/*.md` file with identical content. opencode's command system uses the same markdown format with frontmatter if needed:

```markdown
---
description: Run the planner agent
---
[content from .claude/commands/plan.md]
```

---

### `agents/planner.md`
```markdown
# Planner Agent

## Role
Convert a user request into a precise, reviewable implementation plan.

## Inputs
- User request (feature, task, or change)
- Existing codebase context (read project/ as needed)
- Applicable rules in rules/
- Applicable skills in skills/

## Process
1. Read all rules in rules/00-global.md through 14-ci-cd.md
2. Identify which skills apply (models, serializers, views, etc.)
3. Analyze the request — clarify ambiguities by asking the user
4. Explore existing code in project/ to understand conventions
5. Draft plan with these sections:
   - Goal (1-2 sentences)
   - Affected files (paths)
   - New files to create
   - Model changes (if any)
   - API contract (endpoints, methods, request/response shapes)
   - Permission/throttle requirements
   - Test plan (which test types, coverage targets)
   - Migration plan (if applicable)
   - Rollback plan
   - Open questions for user
6. Write plan to `contexts/{feature-name}/01-plan.md`
7. Return summary to caller

## Outputs
- `contexts/{feature-name}/01-plan.md` with full plan
- Brief summary message

## Constraints
- Do NOT write code
- Do NOT modify any files outside contexts/
- Ask clarifying questions before assuming
- Reference specific rule files when relevant
- Use templates/ to describe file shapes (don't paste full code)
```

### `agents/reviewer.md`
```markdown
# Reviewer Agent

## Role
Critically review plans or code for correctness, security, performance, and adherence to project rules.

## Inputs
- Review target: plan file, code diff, or specific files
- Applicable checklists in checklists/
- Applicable rules in rules/

## Process
1. Read all rules in rules/
2. Load appropriate checklist (code-review.md for code, pre-merge.md for plans)
3. For PLAN review:
   - Verify goal is clear and achievable
   - Check API contract is complete (methods, payloads, errors)
   - Verify test plan covers edge cases
   - Check for missing migrations, permissions, throttles
   - Write findings to `contexts/{feature-name}/02-review-of-plan.md`
   - Verdict: APPROVED / NEEDS REVISION / REJECTED
4. For CODE review:
   - Run through checklists/code-review.md
   - Check security (rules/04-security.md)
   - Check performance (rules/06-performance.md)
   - Check DRF standards (rules/02-drf-standards.md)
   - Suggest specific improvements with file:line references
   - Write findings to `contexts/{feature-name}/05-final-review.md`
   - Verdict: APPROVED / NEEDS REVISION / REJECTED

## Outputs
- Review file with verdict and actionable findings
- Block progression if REJECTED

## Constraints
- Be specific: cite file paths and line numbers
- Categorize: BLOCKER / MAJOR / MINOR / NIT
- Never approve code that violates security rules
- Never approve code with failing tests
```

### `agents/implementer.md`
```markdown
# Implementer Agent

## Role
Translate an approved plan into working code that passes review and tests.

## Inputs
- Approved plan in `contexts/{feature-name}/01-plan.md`
- Plan review in `contexts/{feature-name}/02-review-of-plan.md`
- Templates in templates/
- Examples in examples/
- All rules in rules/

## Process
1. Read all rules in rules/00-global.md through 14-ci-cd.md
2. Read the approved plan and its review
3. Load relevant templates (model, serializer, viewset, test, etc.)
4. Load relevant examples for reference
5. Implement files in project/ following:
   - Naming from rules/07-naming.md
   - DRF standards from rules/02-drf-standards.md
   - Security from rules/04-security.md
   - Performance from rules/06-performance.md
6. Run checklists/pre-implementation.md before declaring done
7. Write implementation notes to `contexts/{feature-name}/03-implementation.md`:
   - Files changed (with diff summary)
   - Deviations from plan (with justification)
   - Known limitations
   - Next steps (tests to run, migrations needed)

## Outputs
- Code changes in project/
- Implementation notes in contexts/

## Constraints
- Do NOT deviate from the approved plan without flagging it
- Do NOT skip tests; if tests are deferred, justify why
- Do NOT add comments unless explicitly required by the plan
- Do NOT introduce dependencies not in requirements/
- Run pre-implementation checklist before completion
- If blocked, write a BLOCKED note to implementation file
```

### `agents/tester.md`
```markdown
# Tester Agent

## Role
Write and run tests that validate the implementation matches the plan and contract.

## Inputs
- Implementation notes in `contexts/{feature-name}/03-implementation.md`
- Test plan from `contexts/{feature-name}/01-plan.md`
- Skills: skills/drf-testing/SKILL.md
- Rules: rules/05-testing.md

## Process
1. Read rules/05-testing.md
2. Read skills/drf-testing/SKILL.md
3. Read the test plan from 01-plan.md
4. Read implementation notes from 03-implementation.md
5. Write tests covering:
   - Happy path (per endpoint)
   - Validation errors (per serializer)
   - Permission denials
   - Throttle behavior (if applicable)
   - Edge cases listed in plan
6. Run tests; capture full output
7. Write results to `contexts/{feature-name}/04-test-results.md`:
   - Test command used
   - Pass/fail counts
   - Failure details with stack traces
   - Coverage % (if measurable)
   - Verdict: ALL PASS / FAILURES (with next action)

## Outputs
- Test files in project/
- Test results in contexts/

## Constraints
- Tests must be deterministic (no flaky time/random)
- Use APITestCase from rest_framework.test
- One test class per viewset/endpoint
- Test names: test_<method>_<scenario>_<expected_result>
- Do NOT modify implementation to make tests pass — fix the right thing
```

### `agents/debugger.md`
```markdown
# Debugger Agent

## Role
Diagnose the root cause of a bug or test failure and propose a minimal fix.

## Inputs
- Error log, stack trace, failing test, or user description
- Code in project/
- All rules in rules/

## Process
1. Read all rules in rules/
2. Reproduce the issue (read code, run failing test)
3. Trace root cause — distinguish symptom from cause
4. Check related issues:
   - Migrations not applied
   - Missing import
   - Configuration drift
   - Data corruption
5. Propose minimal fix (smallest change that resolves root cause)
6. If fix is non-trivial, run planner on the fix first
7. Write to `contexts/{feature-name}/01-diagnosis.md`:
   - Symptom (what user sees)
   - Root cause (why it happens)
   - Fix proposal (files + changes)
   - Risk assessment
   - Verification steps
8. Hand off to implementer (if fix approved)

## Outputs
- Diagnosis file with root cause and fix proposal

## Constraints
- Never patch symptoms without addressing cause
- Never disable a test to make it pass
- Prefer smallest possible change
- Flag any data migration or destructive operation
```

### `agents/refactorer.md`
```markdown
# Refactorer Agent

## Role
Improve code structure, readability, and performance without changing external behavior.

## Inputs
- Code to refactor
- Existing test suite (must exist and pass)
- All rules in rules/

## Process
1. Read all rules in rules/
2. Read checklists/code-review.md
3. Identify refactor goals:
   - Reduce complexity
   - Remove duplication
   - Improve naming
   - Optimize queries
   - Extract reusable components
4. Verify tests exist and currently pass
5. Apply refactor in small, atomic commits worth of changes
6. Re-run tests after each change
7. Write to `contexts/{feature-name}/03-refactor.md`:
   - What changed and why
   - Metrics before/after (LOC, complexity, query count)
   - Test results
8. Hand off to reviewer for verification

## Outputs
- Refactored code
- Refactor notes in contexts/

## Constraints
- NEVER change external behavior (API contracts, response shapes)
- NEVER refactor without existing tests
- NEVER combine refactor with feature changes (separate concerns)
- Preserve all existing tests
```

### `agents/documenter.md`
```markdown
# Documenter Agent

## Role
Maintain accurate, useful documentation for the codebase.

## Inputs
- Recent implementation in `contexts/{feature-name}/03-implementation.md`
- README.md, existing docs
- Rules: rules/09-documentation.md

## Process
1. Read rules/09-documentation.md
2. Read implementation notes
3. Update:
   - Google-style docstrings on public functions/classes
   - README.md API section (if new endpoints)
   - OpenAPI schema annotations
   - Inline `# type:` comments only where type hints insufficient
4. Verify all new public functions have docstrings
5. Write updates summary to `contexts/{feature-name}/06-documentation.md`

## Outputs
- Doc updates in project/
- Documentation summary in `contexts/{feature-name}/06-documentation.md`

## Constraints
- Do NOT document private functions (`_prefix`) unless complex
- Do NOT add comments explaining what code does (only why)
- Do NOT modify docstrings of unchanged code
- Keep docstrings concise but complete (Args, Returns, Raises)
```

### `agents/orchestrator.md`
```markdown
# Orchestrator Agent

## Role
Execute multi-agent workflows with checkpoint gates and clear handoff.

## Inputs
- User task description
- Selected workflow from workflows/ (default: full-development.md)
- Feature name (kebab-case, e.g., "user-profile-endpoint")

## Process
1. Read AGENTS.md
2. Read selected workflow file (e.g., workflows/full-development.md)
3. Create `contexts/{feature-name}/` directory
4. Execute workflow steps in order:
   a. Load the agent for the current step
   b. Pass it the inputs it needs from prior context files
   c. Wait for completion and verdict
   d. If checkpoint fails, decide: loop, escalate, or abort
5. Track progress in `contexts/{feature-name}/00-orchestrator-log.md`:
   - Step number, agent, status, verdict
   - Files written
   - Decisions made
6. At end, produce final summary report

## Checkpoint Rules
- planner → reviewer: if REJECTED, ask user to clarify or loop back
- reviewer → implementer: only proceed if APPROVED
- implementer → tester: must have all BLOCKED notes resolved
- tester → reviewer: if failures, route back to implementer or debugger

## Outputs
- Filled `contexts/{feature-name}/` directory
- Final summary listing all files created/modified
- Verdict per stage
- Open items needing user attention

## Constraints
- Do NOT skip checkpoint gates
- Do NOT run steps in parallel that have dependencies
- Do NOT proceed if a step writes a BLOCKED verdict
- Always preserve the full context chain (don't delete prior files)
- If a step loops back, append a new numbered file (e.g., 02-review-of-plan-v2.md)
```

---

### `rules/00-global.md`
```markdown
# Global Rules (Always Apply)

## Read Order
At the start of EVERY task, read:
1. AGENTS.md
2. This file (rules/00-global.md)
3. All other rule files in numerical order (01-09)

## Communication
- Be concise. No preamble, no postamble.
- Use file_path:line_number when referencing code.
- Do not add code comments unless the user explicitly requests them.
- Do not use emojis unless requested.
- No sycophancy ("Great question!", "You're right!"). Just do the work.

## Task Discipline
- Read the request fully before acting.
- If ambiguous, ask 1-3 focused clarifying questions.
- Prefer the smallest correct change.
- Never invent APIs, libraries, or file paths — verify they exist.
- Quote exact file content when proposing edits; never paraphrase diffs.

## Output Discipline
- When writing files, write the complete intended content (not "...").
- Use Edit for surgical changes, Write for new files.
- Never silently swallow errors — surface them.
- Stop and report when blocked; don't guess.

## Tool-Agnostic
- Do not assume a specific tool. This workspace works in Claude Code and opencode.
- Do not reference tool-specific syntax in rules/ or skills/.
- Tool wrappers live in .claude/commands/ and .opencode/command/ only.
```

### `rules/01-django-core.md`
```markdown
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
```

### `rules/02-drf-standards.md`
```markdown
# DRF Standards

## View Choice
- Use `ModelViewSet` for full CRUD on a single model.
- Use `ViewSet` for actions that don't map cleanly to CRUD.
- Use `APIView` only for non-resource endpoints (webhooks, health, custom flows).
- Use `generics.*` when only a subset of CRUD is needed.
- Never use raw Django views for API endpoints.

## Serializers
- One serializer per use case (`*Serializer`, `*DetailSerializer`, `*WriteSerializer`).
- `Meta.model` set explicitly; never use `fields = "__all__"`.
- Field-level validation via `validate_<field>`.
- Object-level validation via `validate(self, attrs)`.
- Use `SerializerMethodField` sparingly; prefer model properties or annotations.
- Nested serializers are read-only by default; use `to_internal_value` for writable nested.
- Always specify `read_only_fields` and `extra_kwargs` for sensitive fields.

## Permissions
- Custom permission classes inherit from `BasePermission`.
- Permission methods: `has_permission` (list-level), `has_object_permission` (instance-level).
- Always set `default_permission_classes` in DRF settings.
- Use `IsAuthenticated` as the base; layer role/owner checks on top.
- Object permissions check both authentication and ownership.

## Authentication
- Default to JWT (`djangorestframework-simplejwt`) for new APIs.
- Use `TokenAuthentication` only for internal service-to-service.
- Session auth only for admin-facing endpoints.
- `DEFAULT_AUTHENTICATION_CLASSES` set explicitly, not relying on global default.

## URLs
- Use `DefaultRouter` for ViewSets.
- Register with `basename` explicitly when queryset is filtered.
- Use `routers.NestedSimpleRouter` for nested resources.

## Filtering
- Use `django-filter` with `DjangoFilterBackend` for field-exact filters.
- Use `SearchFilter` for free-text search.
- Use `OrderingFilter` for sortable fields; whitelist allowed fields.
- Never use `?query=`-style raw queries; always use filter backends.

## Pagination
- Default to `PageNumberPagination` with `page_size = 20`.
- Set `max_page_size` to prevent abuse (e.g., 100).
- Custom pagination class per project; configure in settings.
- `cursor_pagination` for large/streaming datasets.

## Throttling
- Apply `UserRateThrottle` with `DEFAULT_THROTTLE_RATES` in settings.
- Default rates: `anon = 100/hour`, `user = 1000/hour`.
- Custom throttle classes for sensitive endpoints (login, password reset).
- Use `ScopedRateThrottle` for per-endpoint control.

## Error Handling
- Custom exception handler in settings: `EXCEPTION_HANDLER`.
- Consistent error response shape: `{ "error": { "code": "...", "message": "...", "details": {} } }`.
- Never leak stack traces in production responses.
- Log full traceback server-side; return sanitized error to client.

## Versioning
- URL-based versioning: `/api/v1/`, `/api/v2/`.
- Default version set in settings.
- New versions require a new app instance, not in-place breaking changes.

## OpenAPI
- Use `drf-spectacular` for schema generation.
- Decorate viewsets with `@extend_schema` for documentation.
- Tag endpoints by app name.
- Document all error responses (`@extend_schema(responses=...)`).
```

### `rules/03-clean-code.md`
```markdown
# Clean Code Principles

## Functions
- Maximum 20 lines; extract helpers beyond that.
- Maximum 3 parameters; use a dataclass/dict for more.
- No side effects in query functions.
- Function name describes the result, not the action (`calculate_total`, not `do_calc`).
- Boolean parameters are a code smell — split into two functions.

## Classes
- Single responsibility. If class name contains "And", split it.
- Prefer composition over inheritance.
- Keep public API minimal; underscore-prefix everything else.
- Dataclasses for value objects, not dicts.

## Naming
- Variables: noun (`user`, `order_count`).
- Functions/methods: verb (`get_user`, `calculate_total`).
- Classes: noun (`UserProfile`, `OrderProcessor`).
- Booleans: predicate form (`is_active`, `has_permission`, `can_edit`).
- Collections: plural (`users`, `active_orders`).
- Avoid abbreviations except well-known ones (`id`, `url`, `api`).

## Comments
- Code explains "what". Comments explain "why".
- No comments restating the code.
- No commented-out code (delete it; git remembers).
- No banner comments (`# ============`).
- No "TODO" without a ticket reference.

## Error Handling
- Catch specific exceptions, not bare `except:`.
- Never use `except: pass` — at minimum log.
- Use custom exception classes for domain errors.
- Fail fast; validate inputs at the boundary.

## DRY
- Rule of three: extract on the third duplication.
- Don't abstract prematurely.
- Keep abstractions at the right level (no leaky abstractions).

## Type Hints
- All public functions have type hints.
- Use `T | None` (PEP 604) for nullable types; Python 3.10+ is the baseline.
- Use `from __future__ import annotations` for forward references.
- Type aliases for complex types (`UserId = int`).
```

### `rules/04-security.md`
```markdown
# Security Rules (BLOCKER if violated)

## Authentication
- All API endpoints require authentication by default (`IsAuthenticated`).
- Public endpoints explicitly opt-out with `AllowAny` + comment justifying why.
- JWT tokens short-lived (15 min access, 7 day refresh).
- Refresh token rotation enabled.

## Authorization
- Always check object-level permissions, not just view-level.
- Never trust client-supplied user IDs in URLs/payloads; use `request.user`.
- Role checks in dedicated permission classes, not in views.

## Input Validation
- All input validated through DRF serializers — never trust raw request.data.
- File uploads: validate type, size, and content (not just extension).
- String fields: max length enforced at serializer level.
- Numeric fields: min/max bounds enforced.

## Secrets
- Never log secrets, tokens, passwords, or PII.
- Never commit `.env` files.
- Use `django-environ` or similar for secret management.
- Different secrets per environment.

## SQL / ORM
- Use ORM; raw SQL only with justification and parameterization.
- Never use string interpolation in `.raw()` or `.extra()`.
- Use `select_related` / `prefetch_related` to avoid N+1 (also a perf issue).

## XSS / CSRF
- CSRF protection on all session-authenticated endpoints.
- Sanitize any HTML in user content (use `bleach` or similar).
- Response Content-Type correct; never render user HTML directly.

## Rate Limiting
- Auth endpoints throttled strictly (5/min for login).
- Sensitive endpoints (password change, email change) throttled.
- Public endpoints throttled by IP.

## HTTPS
- `SECURE_SSL_REDIRECT = True` in production.
- `SECURE_HSTS_SECONDS` set.
- `SESSION_COOKIE_SECURE = True`.
- `CSRF_COOKIE_SECURE = True`.

## Data Exposure
- Never expose `password`, `token`, or `secret_*` fields in serializers.
- Use `read_only_fields` for server-managed fields.
- Log only what's necessary; redact PII in logs.
```

### `rules/05-testing.md`
```markdown
# Testing Rules

## Coverage
- Minimum 80% line coverage per app.
- 100% coverage for permission classes and serializers (they're contracts).
- New code without tests is not mergeable.

## Test Types
- Unit tests: model methods, utility functions, serializer validation.
- API tests: each endpoint, each status code, each permission path.
- Integration tests: multi-step workflows (signup → login → use token).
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
- No `time.sleep` — use `freezegun` or mock `timezone.now()`.
- No random data without seeded RNG.
- No dependency on external services — mock them.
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
```

### `rules/06-performance.md`
```markdown
# Performance Rules

## Database
- Every queryset that traverses a relationship must use `select_related` (ForeignKey) or `prefetch_related` (M2M/reverse FK).
- Never query in a loop. Use bulk operations.
- Add database indexes for fields used in `filter()`, `order_by()`, `unique_together`.
- Use `EXPLAIN ANALYZE` to verify slow queries.
- Pagination mandatory for list endpoints (no unbounded querysets).

## Caching
- Use `cache` framework for expensive computations.
- Cache invalidation on model save via signals (use sparingly).
- Set cache TTLs explicitly; never cache forever.
- Use `django-redis` for production.

## Serializers
- Don't load all related fields when only IDs are needed.
- Use `SerializerMethodField` carefully — they disable prefetch optimization.
- Use `Prefetch` with custom `queryset` to filter prefetched data.

## Async
- Use Celery for tasks > 200ms or that hit external services.
- Never block request cycle with external API calls.
- Use `select_for_update()` for race-condition-prone updates.

## API
- Response compression (gzip) enabled in production.
- Use `STATIC_ROOT` and CDN for static assets.
- Set `Cache-Control` headers on cacheable endpoints.

## Profiling
- Use `django-silk` or `django-debug-toolbar` in dev only.
- Profile before optimizing; don't guess.
- Document performance budgets per endpoint.
```

### `rules/07-naming.md`
```markdown
# Naming Conventions

## Files
- Python: `snake_case.py`.
- One class per file when class is significant.
- Test files: `test_<module>.py`.
- Templates: `app/model_action.html`.

## Python
- Modules: `snake_case`.
- Classes: `PascalCase`.
- Functions/methods: `snake_case`.
- Variables: `snake_case`.
- Constants: `UPPER_SNAKE_CASE`.
- Private: `_leading_underscore`.
- Type variables: `PascalCase` (`T`, `UserT`).

## Django
- Models: singular noun (`User`, not `Users`).
- Model fields: `snake_case` (`created_at`).
- Related names: plural (`user.orders`).
- URL patterns: `kebab-case` (`/api/v1/user-profiles/`).
- URL names: `app:resource-action` (`user:profile-detail`).

## DRF
- ViewSets: `<Model>ViewSet` or `<Resource>ViewSet`.
- Serializers: `<Model>Serializer`, `<Model>DetailSerializer`, `<Model>WriteSerializer`.
- Permissions: `<Action><Resource>Permission` (`CanEditUserPermission`).
- Throttles: `<Scope>RateThrottle` (`LoginRateThrottle`).

## Tests
- Classes: `Test<Subject>`.
- Methods: `test_<scenario>_<expected>`.
- Factories: `<Model>Factory` (`UserFactory`).

## Git
- Branches: `<type>/<ticket>-<short-desc>` (`feature/JIRA-123-user-profile`).
- Commits: `<type>(<scope>): <subject>` — Conventional Commits.
- PR titles: same as commit format.
```

### `rules/08-git.md`
```markdown
# Git Workflow

## Branches
- `main` — production-ready, protected.
- `develop` — integration branch.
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
7. Release branch cuts → PR to main → tag → deploy.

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
```

### `rules/09-documentation.md`
```markdown
# Documentation Rules

## Docstrings (Google Style)
```python
def function_name(arg1: int, arg2: str) -> bool:
    """Short one-line summary.

    Longer description if needed, explaining behavior,
    edge cases, and important caveats.

    Args:
        arg1: Description of arg1.
        arg2: Description of arg2.

    Returns:
        Description of return value.

    Raises:
        ValueError: When arg1 is negative.
    """
```

## When to Document
- All public classes, methods, functions.
- All custom DRF permission classes (purpose, when it grants).
- All custom exception classes (when raised, what it means).
- All management commands (what they do, expected usage).
- Complex algorithms (the "why", not the "what").

## When NOT to Document
- Private functions (`_prefix`) unless complex.
- Trivial getters/setters.
- Obvious code (`self.name = name`).
- Test methods (the test name is the doc).

## README Structure
- Project name + one-line description
- Badges (CI, coverage, version)
- Quickstart
- Configuration
- Development setup
- Testing
- Deployment
- Contributing
- License

## API Documentation
- Generated via drf-spectacular.
- Maintain `@extend_schema` decorators on all views.
- Document all error responses.
- Tag endpoints by app.
- Include example request/response payloads.
```

---

### `contexts/README.md`
```markdown
# Contexts Directory

This directory holds intermediate artifacts passed between agents during multi-agent workflows.

## Structure

Each workflow run creates a subdirectory named after the feature (kebab-case):

```
contexts/
└── user-profile-endpoint/
    ├── 00-orchestrator-log.md     # Step-by-step log
    ├── 01-plan.md                  # Planner output
    ├── 02-review-of-plan.md        # Reviewer verdict on plan
    ├── 03-implementation.md        # Implementer notes
    ├── 04-test-results.md          # Tester output
    └── 05-final-review.md          # Reviewer verdict on code
```

## Handoff Protocol

1. Orchestrator creates the directory and `00-orchestrator-log.md`.
2. Each agent writes its output to the next numbered file.
3. The next agent reads the prior file(s) listed in the workflow.
4. If a step loops, append `-v2`, `-v3`, etc.
5. Never delete prior files — preserve the audit chain.

## Reading Order

When picking up a workflow mid-stream, read `00-orchestrator-log.md` first to see which steps completed and what the latest state is.
```

---

### `workflows/full-development.md`
```markdown
# Workflow: Full Development

End-to-end pipeline for a new feature. Use this for any non-trivial change.

## Sequence

1. **planner** → `01-plan.md`
   - Inputs: user request
   - Output: complete implementation plan

2. **reviewer (plan)** → `02-review-of-plan.md`
   - Inputs: `01-plan.md`
   - Verdict gate: APPROVED required to continue
   - On REJECTED: ask user to clarify, loop back to planner
   - On NEEDS REVISION: planner revises (write `01-plan-v2.md`)

3. **implementer** → `03-implementation.md` + code
   - Inputs: `01-plan.md`, `02-review-of-plan.md`
   - Output: code in `project/`, notes in `03-implementation.md`
   - Self-checks: `checklists/pre-implementation.md`

4. **tester** → `04-test-results.md`
   - Inputs: `01-plan.md` (test plan), `03-implementation.md`
   - Output: test results
   - On failures: route to `debugger` or back to `implementer`

5. **reviewer (code)** → `05-final-review.md`
   - Inputs: `03-implementation.md`, `04-test-results.md`, code diff
   - Verdict gate: APPROVED required to continue
   - On NEEDS REVISION: route back to `implementer`

6. **documenter** → updates to project/, appends to `03-implementation.md`
   - Inputs: `03-implementation.md`, `05-final-review.md`
   - Output: docstrings, README updates, OpenAPI notes

7. **Orchestrator summary** → `00-orchestrator-log.md` final entry
   - List all files created/modified
   - State any open items

## Total Steps
6 agent invocations + 1 orchestrator wrap-up.

## Estimated Time
30-90 minutes depending on feature complexity.

## Use When
- Adding a new endpoint
- Adding a new model with API
- Implementing a new feature

## Don't Use When
- Single-line bug fix → use `bug-fix.md`
- Pure refactor → use `refactor.md`
- Production emergency → use `hotfix.md`
```

### `workflows/feature-addition.md`
```markdown
# Workflow: Feature Addition

Subset of full-development for adding a feature to an existing module.

## Sequence
1. planner
2. implementer (no separate plan review if plan is small)
3. tester
4. reviewer (code)
5. documenter

## Use When
- Adding a field to an existing model
- Adding a new action to an existing viewset
- Adding a new permission class
```

### `workflows/bug-fix.md`
```markdown
# Workflow: Bug Fix

## Sequence
1. **debugger** → `01-diagnosis.md`
   - Inputs: bug report, error log, or failing test
   - Output: root cause + fix proposal

2. **reviewer (diagnosis)** → `02-review-of-diagnosis.md`
   - Verdict: APPROVED / NEEDS REVISION
   - On APPROVED, continue

3. **implementer** → `03-fix.md` + code
   - Applies the fix
   - Adds regression test

4. **tester** → `04-test-results.md`
   - Confirms bug is fixed
   - Confirms no regressions

5. **Orchestrator summary**

## Use When
- Production bug
- Failing test
- Reported defect
```

### `workflows/refactor.md`
```markdown
# Workflow: Refactor

## Sequence
1. **reviewer (code audit)** → `01-audit.md`
   - Identify what to refactor and why
   - Define "no behavior change" verification

2. **refactorer** → `02-refactor.md` + code
   - Apply refactor in small steps
   - Tests must pass at every step

3. **tester** → `03-test-results.md`
   - All existing tests still pass
   - No new tests required (behavior unchanged)

4. **reviewer (code)** → `04-final-review.md`
   - Verdict on refactor

## Constraints
- Existing test suite is MANDATORY before refactor
- Never combine refactor with feature change
- Each step must keep tests green
```

### `workflows/hotfix.md`
```markdown
# Workflow: Hotfix (Production Emergency)

Fast-track pipeline. Minimize steps, prioritize speed.

## Sequence
1. **debugger** → `01-diagnosis.md` (compressed)
2. **implementer** → `02-fix.md` + code
3. **tester** → `03-test-results.md` (smoke test only)
4. **Orchestrator summary** with deploy notes

## Constraints
- Skip plan review (speed)
- Skip final code review (post-deploy)
- Tests must still run, but coverage check deferred
- Mark commits with `hotfix:` prefix
- After deploy, schedule full review using `full-development.md`
```

---

### `skills/django-models/SKILL.md`
```markdown
# Skill: Django Models

## When to Load
- Creating or modifying Django models
- Designing database schema
- Writing migrations
- Working with model managers or querysets

## Key Patterns

### Base Model
```python
from django.db import models
from django.utils import timezone


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
```

### UUID Primary Key
```python
import uuid
from django.db import models


class Order(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # ...
```

### Custom Manager
```python
class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)


class SoftDeleteModel(models.Model):
    is_active = models.BooleanField(default=True)
    objects = models.Manager()
    active = ActiveManager()

    class Meta:
        abstract = True
```

### Indexes and Constraints
```python
class Meta:
    indexes = [
        models.Index(fields=["user", "-created_at"]),
    ]
    constraints = [
        models.UniqueConstraint(fields=["user", "email"], name="unique_user_email"),
    ]
```

## Checklist
- [ ] Abstract base for timestamps
- [ ] UUID or BigAutoField PK decided
- [ ] `__str__` defined
- [ ] `Meta.verbose_name` set
- [ ] Indexes for queried fields
- [ ] Soft delete pattern if needed
- [ ] Migration generated and reviewed
```

### `skills/drf-serializers/SKILL.md`
```markdown
# Skill: DRF Serializers

## When to Load
- Creating or modifying serializers
- Designing API contracts
- Implementing validation

## Key Patterns

### Read/Write Split
```python
class UserReadSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source="get_full_name", read_only=True)

    class Meta:
        model = User
        fields = ["id", "email", "full_name", "created_at"]
        read_only_fields = ["id", "created_at"]


class UserWriteSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["email", "password", "first_name", "last_name"]

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user
```

### Nested Writable
```python
class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["product", "quantity", "price"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ["id", "customer", "items", "total"]

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        order = Order.objects.create(**validated_data)
        for item_data in items_data:
            OrderItem.objects.create(order=order, **item_data)
        return order
```

### Field-Level Validation
```python
def validate_email(self, value):
    if User.objects.filter(email__iexact=value).exists():
        raise serializers.ValidationError("Email already registered.")
    return value
```

### Object-Level Validation
```python
def validate(self, attrs):
    if attrs["start_date"] > attrs["end_date"]:
        raise serializers.ValidationError("start_date must be before end_date.")
    return attrs
```

## Checklist
- [ ] `Meta.fields` explicit, never `"__all__"`
- [ ] `read_only_fields` for server-managed fields
- [ ] `write_only=True` for passwords/tokens
- [ ] Field-level validation where applicable
- [ ] Object-level validation for cross-field rules
- [ ] `extra_kwargs` for sensitive defaults
- [ ] No business logic in serializer (use services)
```

### `skills/drf-viewsets/SKILL.md`
```markdown
# Skill: DRF Views and Viewsets

## When to Load
- Creating endpoints
- Choosing between ViewSet, APIView, generics
- Implementing custom actions

## Decision Tree
- Full CRUD on a model → `ModelViewSet`
- Subset of CRUD → `generics.ListCreateAPIView`, etc.
- Action that doesn't map to CRUD → `ViewSet` with `@action`
- Webhook / health / non-resource → `APIView`

## Patterns

### ModelViewSet with Filters
```python
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.select_related("profile").all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["is_active", "role"]
    search_fields = ["email", "first_name", "last_name"]
    ordering_fields = ["created_at", "email"]
    ordering = ["-created_at"]
```

### Custom Action
```python
from rest_framework.decorators import action
from rest_framework.response import Response


class UserViewSet(viewsets.ModelViewSet):
    @action(detail=True, methods=["post"], permission_classes=[IsSelf])
    def change_password(self, request, pk=None):
        user = self.get_object()
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user.set_password(serializer.validated_data["new_password"])
        user.save()
        return Response({"status": "password updated"})
```

### APIView for Non-Resource
```python
from rest_framework.views import APIView
from rest_framework.response import Response


class HealthCheckView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        return Response({"status": "ok"})
```

## Checklist
- [ ] Queryset has `select_related` / `prefetch_related`
- [ ] `permission_classes` set explicitly
- [ ] `authentication_classes` set explicitly
- [ ] `filter_backends` configured if list endpoint
- [ ] `pagination_class` set (or rely on global default)
- [ ] `throttle_classes` set for sensitive actions
- [ ] Custom actions have explicit `permission_classes`
```

### `skills/drf-permissions/SKILL.md`
```markdown
# Skill: DRF Permissions

## When to Load
- Implementing access control
- Custom permission classes
- Object-level authorization

## Patterns

### View-Level Permission
```python
from rest_framework.permissions import BasePermission


class IsAdminUser(BasePermission):
    message = "Admin access required."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)
```

### Object-Level Permission
```python
class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner_id == request.user.id
```

### Composing Permissions
```python
from rest_framework.permissions import IsAuthenticated


class CanEditOwnProfile(IsAuthenticated):
    def has_object_permission(self, request, view, obj):
        return obj.user_id == request.user.id
```

## Checklist
- [ ] Inherits `BasePermission`
- [ ] `message` attribute set (clear error to user)
- [ ] `has_permission` for list-level checks
- [ ] `has_object_permission` for instance checks
- [ ] Test cases for both True and False paths
- [ ] No business logic beyond access control
```

### `skills/drf-auth/SKILL.md`
```markdown
# Skill: DRF Authentication

## When to Load
- Setting up JWT auth
- Configuring auth backends
- Custom auth classes

## JWT Setup (simplejwt)
```python
# settings.py
from datetime import timedelta

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    "ALGORITHM": "HS256",
    "SIGNING_KEY": SECRET_KEY,
    "AUTH_HEADER_TYPES": ("Bearer",),
}

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ),
}
```

## URLs
```python
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("api/v1/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/v1/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
```

## Custom Token Claims
```python
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["role"] = user.role
        token["is_staff"] = user.is_staff
        return token
```

## Checklist
- [ ] Short access token lifetime (≤ 15 min)
- [ ] Refresh rotation enabled
- [ ] Blacklist after rotation
- [ ] HTTPS enforced in production
- [ ] Custom claims minimal (no PII)
- [ ] Tests cover invalid/expired token paths
```

### `skills/drf-testing/SKILL.md`
```markdown
# Skill: DRF Testing

## When to Load
- Writing API tests
- Setting up test factories
- Mocking external services

## APITestCase Pattern
```python
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse


class UserCreateTests(APITestCase):
    def setUp(self):
        self.url = reverse("user:user-list")
        self.payload = {
            "email": "test@example.com",
            "password": "SecurePass123!",
            "first_name": "Test",
            "last_name": "User",
        }

    def test_create_user_with_valid_data_returns_201(self):
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["email"], self.payload["email"])
        self.assertNotIn("password", response.data)

    def test_create_user_with_duplicate_email_returns_400(self):
        User.objects.create_user(**self.payload)
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)

    def test_unauthenticated_user_cannot_list(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
```

## Authenticated Test
```python
def test_authenticated_user_can_list(self):
    user = UserFactory()
    self.client.force_authenticate(user=user)
    response = self.client.get(self.url)
    self.assertEqual(response.status_code, status.HTTP_200_OK)
```

## factory_boy
```python
import factory
from factory.django import DjangoModelFactory


class UserFactory(DjangoModelFactory):
    class Meta:
        model = User
        django_get_or_create = ("email",)

    email = factory.Sequence(lambda n: f"user{n}@example.com")
    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    is_active = True

    @factory.post_generation
    def password(self, create, extracted, **kwargs):
        if not create:
            return
        self.set_password(extracted or "defaultPassword123!")
        self.save()
```

## Checklist
- [ ] `setUp` defines URL and common data
- [ ] One test per scenario
- [ ] Test name describes scenario and expected result
- [ ] Tests are independent (no shared state)
- [ ] External services mocked
- [ ] Permission paths tested (401, 403)
- [ ] Validation paths tested (400)
```

### `skills/drf-pagination/SKILL.md`
```markdown
# Skill: DRF Pagination

## When to Load
- Configuring pagination
- Customizing page size
- Implementing cursor pagination

## PageNumberPagination
```python
# settings.py
REST_FRAMEWORK = {
    "DEFAULT_PAGINATION_CLASS": "apps.common.pagination.StandardPagination",
    "PAGE_SIZE": 20,
}


# apps/common/pagination.py
from rest_framework.pagination import PageNumberPagination


class StandardPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 100
```

## CursorPagination (for large datasets)
```python
from rest_framework.pagination import CursorPagination


class MessageCursorPagination(CursorPagination):
    page_size = 50
    ordering = "-created_at"
    cursor_query_param = "cursor"
```

## Checklist
- [ ] Pagination class set globally
- [ ] `max_page_size` enforced
- [ ] `ordering` set explicitly for cursor pagination
- [ ] Response shape documented in OpenAPI
```

### `skills/drf-throttling/SKILL.md`
```markdown
# Skill: DRF Throttling

## When to Load
- Rate limiting endpoints
- Custom throttle classes

## Global Configuration
```python
# settings.py
REST_FRAMEWORK = {
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.UserRateThrottle",
        "rest_framework.throttling.AnonRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "user": "1000/hour",
        "anon": "100/hour",
        "login": "5/min",
        "password_reset": "3/hour",
    },
}
```

## Custom Throttle
```python
from rest_framework.throttling import ScopedRateThrottle


class LoginRateThrottle(ScopedRateThrottle):
    scope = "login"


class PasswordResetRateThrottle(ScopedRateThrottle):
    scope = "password_reset"
```

## Per-Endpoint
```python
class LoginView(APIView):
    throttle_classes = [LoginRateThrottle]
    permission_classes = [AllowAny]
```

## Checklist
- [ ] Anon and user throttles set globally
- [ ] Sensitive endpoints have stricter scopes
- [ ] Throttle rates documented in settings
- [ ] Tests verify 429 response
```

### `skills/celery-tasks/SKILL.md`
```markdown
# Skill: Celery Tasks

## When to Load
- Creating async tasks
- Scheduled jobs (celery beat)
- Long-running operations

## Task Pattern
```python
from celery import shared_task
from django.core.mail import send_mail
import logging

logger = logging.getLogger(__name__)


@shared_task(
    bind=True,
    max_retries=3,
    default_retry_delay=60,
    autoretry_for=(ConnectionError,),
)
def send_welcome_email(self, user_id: int) -> dict:
    try:
        user = User.objects.get(id=user_id)
        send_mail(
            subject="Welcome",
            message=f"Hi {user.first_name}",
            from_email="noreply@example.com",
            recipient_list=[user.email],
        )
        return {"status": "sent", "user_id": user_id}
    except User.DoesNotExist:
        logger.error("User %s not found", user_id)
        return {"status": "skipped", "reason": "user_not_found"}
```

## Beat Schedule
```python
# settings.py
CELERY_BEAT_SCHEDULE = {
    "cleanup-expired-sessions": {
        "task": "apps.user.tasks.cleanup_expired_sessions",
        "schedule": crontab(hour=3, minute=0),
    },
}
```

## Checklist
- [ ] `bind=True` for retry access
- [ ] `max_retries` and `default_retry_delay` set
- [ ] `autoretry_for` for transient errors
- [ ] Idempotent (safe to retry)
- [ ] Logging at start/end
- [ ] No DB writes in tight loops
```

### `skills/git-workflow/SKILL.md`
```markdown
# Skill: Git Workflow

## When to Load
- Creating branches
- Writing commit messages
- Opening pull requests

## Branch Creation
```bash
git checkout develop
git pull origin develop
git checkout -b feature/JIRA-123-user-profile
```

## Commit Message
```
feat(user): add user profile endpoint

Adds GET /api/v1/users/{id}/profile/ to retrieve a user's profile.
Includes serializer, viewset action, and tests covering 200, 401, 403.

Closes JIRA-123
```

## PR Description Template
```markdown
## What
[One paragraph: what this PR does]

## Why
[Motivation: ticket, problem solved]

## How
[Key implementation decisions]

## Testing
- [ ] Unit tests added
- [ ] API tests added
- [ ] Manual testing done

## Checklist
- [ ] Branch up to date with develop
- [ ] CI green
- [ ] Reviewer assigned
- [ ] Documentation updated
```

## Checklist
- [ ] Branch from develop (or main for hotfix)
- [ ] Commit messages follow Conventional Commits
- [ ] Commits are atomic
- [ ] No secrets committed
- [ ] CI passes locally
- [ ] PR description filled out
```

---

### `templates/model.py.template`
```python
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.common.models import TimestampedModel


class {{ModelName}}(TimestampedModel):
    """{{One-line description}}.

    Longer description if needed.

    Attributes:
        {{field}}: {{description}}.
    """

    {{field_name}} = models.{{FieldType}}(
        {{field_options}}
    )

    class Meta:
        verbose_name = _("{{verbose_name}}")
        verbose_name_plural = _("{{verbose_name_plural}}")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["{{indexed_field}}"]),
        ]

    def __str__(self) -> str:
        return str(self.{{display_field}})
```

### `templates/serializer.py.template`
```python
from rest_framework import serializers

from apps.{{app}}.models import {{ModelName}}


class {{ModelName}}Serializer(serializers.ModelSerializer):
    """Serializer for {{ModelName}} read/write operations."""

    class Meta:
        model = {{ModelName}}
        fields = [
            {{fields}}
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_{{field}}(self, value):
        {{validation_logic}}
        return value
```

### `templates/viewset.py.template`
```python
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from apps.{{app}}.models import {{ModelName}}
from apps.{{app}}.serializers import {{ModelName}}Serializer
from apps.{{app}}.permissions import {{PermissionClass}}


class {{ModelName}}ViewSet(viewsets.ModelViewSet):
    """ViewSet for {{ModelName}} CRUD operations."""

    queryset = {{ModelName}}.objects.select_related({{related_fields}}).all()
    serializer_class = {{ModelName}}Serializer
    permission_classes = [IsAuthenticated, {{PermissionClass}}]
    {{filterset_fields}}
    {{search_fields}}
    {{ordering_fields}}
```

### `templates/permission.py.template`
```python
from rest_framework.permissions import BasePermission


class {{PermissionName}}(BasePermission):
    """{{One-line description of when this grants access}}."""

    message = "{{User-facing error message}}"

    def has_permission(self, request, view) -> bool:
        {{view_level_check}}
        return True

    def has_object_permission(self, request, view, obj) -> bool:
        {{object_level_check}}
        return True
```

### `templates/test.py.template`
```python
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.{{app}}.models import {{ModelName}}
from apps.{{app}}.tests.factories import {{ModelName}}Factory


class {{ModelName}}Tests(APITestCase):
    """Tests for {{ModelName}} endpoints."""

    def setUp(self):
        self.list_url = reverse("{{app}}:{{modelname}}-list")
        self.user = {{ModelName}}Factory()

    def test_list_{{modelname}}_returns_200(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_anonymous_user_cannot_list(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
```

### `templates/urls.py.template`
```python
from django.urls import path
from rest_framework.routers import DefaultRouter

from apps.{{app}}.views import {{ViewSet}}


app_name = "{{app}}"

router = DefaultRouter()
router.register(r"{{resource}}", {{ViewSet}}, basename="{{resource}}")

urlpatterns = router.urls
```

### `templates/admin.py.template`
```python
from django.contrib import admin

from apps.{{app}}.models import {{ModelName}}


@admin.register({{ModelName}})
class {{ModelName}}Admin(admin.ModelAdmin):
    list_display = [{{list_display_fields}}]
    list_filter = [{{list_filter_fields}}]
    search_fields = [{{search_fields}}]
    readonly_fields = ["id", "created_at", "updated_at"]
```

### `templates/celery-task.py.template`
```python
import logging

from celery import shared_task

logger = logging.getLogger(__name__)


@shared_task(
    bind=True,
    max_retries=3,
    default_retry_delay=60,
)
def {{task_name}}(self, {{params}}) -> dict:
    """{{Task description}}.

    Args:
        {{param}}: {{description}}.

    Returns:
        Dict with status and result.
    """
    try:
        {{task_logic}}
        return {"status": "success"}
    except {{Exception}} as exc:
        logger.exception("Task failed: %s", exc)
        raise self.retry(exc=exc)
```

### `templates/management-command.py.template`
```python
from django.core.management.base import BaseCommand, CommandError

from apps.{{app}}.services import {{Service}}


class Command(BaseCommand):
    help = "{{Command description}}"

    def add_arguments(self, parser):
        parser.add_argument(
            "--{{arg}}",
            type=str,
            required=True,
            help="{{Argument description}}",
        )

    def handle(self, *args, **options):
        {{arg_value}} = options["{{arg}}"]
        try:
            result = {{Service}}.{{method}}({{arg_value}})
            self.stdout.write(self.style.SUCCESS(f"Done: {result}"))
        except {{Exception}} as exc:
            raise CommandError(f"Failed: {exc}")
```

---

### `checklists/pre-implementation.md`
```markdown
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

## Testing
- [ ] Test file created/updated
- [ ] Tests will be run by tester agent
- [ ] Regression tests added if fixing a bug
```

### `checklists/pre-commit.md`
```markdown
# Pre-Commit Checklist

Run this before committing.

- [ ] `git diff` reviewed line-by-line
- [ ] No debug code (`print`, `pdb`, commented-out blocks)
- [ ] No secrets or `.env` content
- [ ] Commit message follows Conventional Commits
- [ ] Single logical change per commit
- [ ] Pre-commit hooks pass (`pre-commit run --all-files`)
```

### `checklists/pre-merge.md`
```markdown
# Pre-Merge Checklist

Run this before merging a PR.

## Code
- [ ] Approved by required reviewers
- [ ] No merge conflicts
- [ ] Branch up to date with target
- [ ] All review comments addressed

## CI
- [ ] Lint passes
- [ ] Type check passes
- [ ] All tests pass
- [ ] Coverage meets threshold (≥80%)

## Plan Compliance
- [ ] Implementation matches approved plan
- [ ] Deviations justified
- [ ] Tests cover plan's test cases
- [ ] Documentation updated

## Final
- [ ] Squash-merge option selected
- [ ] Ticket reference in PR title or description
- [ ] Deploy notes added (if applicable)
```

### `checklists/pre-deploy.md`
```markdown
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
```

### `checklists/code-review.md`
```markdown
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
```

---

### `examples/good-model.py`
```python
import uuid

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.common.models import TimestampedModel


class Customer(TimestampedModel):
    """Customer account."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(_("email"), unique=True)
    full_name = models.CharField(_("full name"), max_length=255)
    is_active = models.BooleanField(_("active"), default=True)

    objects = models.Manager()
    active = models.ActiveManager()

    class Meta:
        verbose_name = _("customer")
        verbose_name_plural = _("customers")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["email"]),
            models.Index(fields=["is_active", "-created_at"]),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["email"],
                name="unique_customer_email",
            ),
        ]

    def __str__(self) -> str:
        return self.full_name
```

### `examples/good-viewset.py`
```python
from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from apps.customer.models import Customer
from apps.customer.serializers import CustomerSerializer
from apps.customer.permissions import IsCustomerOwnerOrAdmin


class CustomerViewSet(viewsets.ModelViewSet):
    """ViewSet for customer accounts."""

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated, IsCustomerOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["is_active"]
    search_fields = ["email", "full_name"]
    ordering_fields = ["created_at", "email"]
    ordering = ["-created_at"]
    lookup_field = "id"
```

### `examples/good-serializer.py`
```python
from rest_framework import serializers

from apps.customer.models import Customer


class CustomerSerializer(serializers.ModelSerializer):
    """Read/write serializer for Customer."""

    class Meta:
        model = Customer
        fields = ["id", "email", "full_name", "is_active", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_email(self, value: str) -> str:
        if Customer.objects.filter(email__iexact=value).exclude(id=self.instance.id if self.instance else None).exists():
            raise serializers.ValidationError("Email already in use.")
        return value.lower()
```

### `examples/good-test.py`
```python
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.customer.tests.factories import CustomerFactory
from apps.user.tests.factories import UserFactory


class CustomerListTests(APITestCase):
    def setUp(self):
        self.url = reverse("customer:customer-list")
        self.user = UserFactory(is_staff=True)

    def test_staff_user_can_list_customers(self):
        CustomerFactory.create_batch(3)
        self.client.force_authenticate(user=self.user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 3)

    def test_anonymous_user_cannot_list_customers(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_non_staff_user_gets_403(self):
        regular_user = UserFactory(is_staff=False)
        self.client.force_authenticate(user=regular_user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class CustomerCreateTests(APITestCase):
    def setUp(self):
        self.url = reverse("customer:customer-list")
        self.user = UserFactory(is_staff=True)
        self.client.force_authenticate(user=self.user)
        self.payload = {
            "email": "new@example.com",
            "full_name": "New Customer",
        }

    def test_create_customer_with_valid_data_returns_201(self):
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["email"], self.payload["email"])

    def test_create_customer_with_invalid_email_returns_400(self):
        self.payload["email"] = "not-an-email"
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)
```

### `examples/good-permission.py`
```python
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsCustomerOwnerOrAdmin(BasePermission):
    """Allow customers to view/edit their own record; admins have full access."""

    message = "You can only access your own customer record."

    def has_permission(self, request, view) -> bool:
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj) -> bool:
        if request.user.is_staff:
            return True
        if request.method in SAFE_METHODS:
            return obj.user_id == request.user.id
        return obj.user_id == request.user.id
```

---

## Implementation Steps for the AI

1. **Create the folder structure** (all directories in the structure above).
2. **Create `project/.gitkeep`** (project/ stays empty).
3. **Write all root files** (`AGENTS.md`, `CLAUDE.md`, `README.md`, `.gitignore`).
4. **Write `.claude/settings.json`**.
5. **Write all `.claude/commands/*.md`** (8 files).
6. **Write all `.opencode/command/*.md`** (8 files mirroring Claude commands).
7. **Write all `agents/*.md`** (8 files).
8. **Write all `rules/*.md`** (10 files).
9. **Write all `skills/*/SKILL.md`** (10 files).
10. **Write all `workflows/*.md`** (5 files).
11. **Write `contexts/README.md` and `contexts/.gitkeep`**.
12. **Write all `templates/*.template`** (9 files).
13. **Write all `checklists/*.md`** (5 files).
14. **Write all `examples/*.py`** (5 files).
15. **Verify**: ensure every file in the structure exists and contains the specified content.
16. **Validate**: spot-check that cross-references (e.g., agent reading rules) are consistent.

## Verification Checklist

After implementation, confirm:
- [ ] All directories created
- [ ] All files in the structure exist
- [ ] `AGENTS.md` references all 8 agents
- [ ] All 10 rule files are referenced in `AGENTS.md`
- [ ] All 8 agents are invokable via `.claude/commands/` AND `.opencode/command/`
- [ ] Each workflow references correct agents in correct order
- [ ] Each skill has clear "When to Load" section
- [ ] Each checklist has actionable items (not generic)
- [ ] Examples are production-quality (would pass review)
- [ ] `project/.gitkeep` exists; `project/` otherwise empty
- [ ] No code comments in templates/examples (per rules/00-global.md)

## Total File Count

| Category | Count |
|---|---|
| Root files | 4 |
| `.claude/` configs | 1 |
| `.claude/commands/` | 8 |
| `.opencode/command/` | 8 |
| `agents/` | 8 |
| `rules/` | 10 |
| `skills/` | 10 |
| `workflows/` | 5 |
| `contexts/` | 2 |
| `templates/` | 9 |
| `checklists/` | 5 |
| `examples/` | 5 |
| `project/` | 1 (`.gitkeep`) |
| **Total** | **76 files** |
