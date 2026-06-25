# Agentic Workflow Workspace

An opinionated, tool-agnostic agentic workflow workspace for Django REST Framework projects.
Compatible with both **Claude Code** and **opencode**.

## What This Is

A set of role-based agents, always-on rules, DRF-specific skills, workflows,
templates, checklists, and examples that together provide a disciplined,
auditable development pipeline for Django/DRF codebases.

## Layout

```
.
├── AGENTS.md                # Master agent registry (read first)
├── CLAUDE.md                # Claude Code entry point
├── README.md
├── .gitignore
├── .claude/commands/        # Claude Code slash commands
├── .opencode/command/       # opencode slash commands
├── agents/                  # Role-based agent prompts
├── rules/                   # Always-on rules (00-09, read in order)
├── skills/                  # On-demand DRF/Django skill files
├── workflows/               # Multi-agent pipeline definitions
├── contexts/                # Inter-agent handoff artifacts (transient)
├── templates/               # File scaffolding templates
├── checklists/              # Pre-implementation / pre-commit / etc.
├── examples/                # Production-grade reference snippets
└── project/                 # Your Django project (populate this)
```

## Agents

| Agent | Purpose | Invoke |
|---|---|---|
| planner | Create implementation plan | `/plan` |
| reviewer | Review plan or code | `/review` |
| implementer | Write code from approved plan | `/implement` |
| tester | Write/run tests | `/test` |
| debugger | Diagnose and fix issues | `/debug` |
| refactorer | Improve existing code | `/refactor` |
| documenter | Update docs and docstrings | `/document` |
| orchestrator | Run a full multi-agent pipeline | `/full-cycle` |

See `AGENTS.md` for the canonical registry and `agents/` for each agent's
prompt, inputs, process, outputs, and constraints.

## Workflows

| Workflow | Use When |
|---|---|
| `full-development.md` | New endpoint, new model, non-trivial feature |
| `feature-addition.md` | Adding a field / action / permission to existing module |
| `bug-fix.md` | Production bug, failing test, reported defect |
| `refactor.md` | Structural improvement with no behavior change |
| `hotfix.md` | Production emergency (compressed pipeline) |

## Rules

Always-on rules live in `rules/` and are read in numerical order at the start
of every task:

| # | File | Scope |
|---|---|---|
| 00 | global.md | Communication, task discipline, output discipline |
| 01 | django-core.md | Project layout, models, settings, migrations, URLs, admin |
| 02 | drf-standards.md | Views, serializers, permissions, auth, pagination, throttling, errors, versioning, OpenAPI |
| 03 | clean-code.md | Functions, classes, naming, comments, error handling, DRY, type hints |
| 04 | security.md | Auth/authz, input validation, secrets, SQL/XSS/CSRF, rate limiting, HTTPS, data exposure (BLOCKER) |
| 05 | testing.md | Coverage, structure, DRF testing, determinism |
| 06 | performance.md | DB, caching, serializers, async, API, profiling |
| 07 | naming.md | Files, Python, Django, DRF, tests, git |
| 08 | git.md | Branches, conventional commits, workflow, safety, pre-commit hooks |
| 09 | documentation.md | Docstrings (Google style), when to / not to document, README, API docs |
| 10 | logging-observability.md | Logging framework, levels, structured logging, correlation IDs, PII redaction, metrics |
| 11 | error-handling.md | Exception hierarchy, DRF exception handler, error code taxonomy, HTTP status usage, 404 vs 403 |
| 12 | database-transactions.md | Atomic blocks, savepoints, select_for_update, on_commit hooks, race conditions, nested transactions |
| 13 | api-design.md | REST conventions, HTTP method semantics, status codes, idempotency, partial updates, bulk operations, versioning, async operations |
| 14 | ci-cd.md | Pipeline stages, CI commands, coverage gates, security scanning, build, deployment, migration strategy, rollback |

## Skills

Load on-demand when a task matches the skill's scope. See `AGENTS.md` for the
full list and the "When to Load" section of each `skills/*/SKILL.md`.

**Process skills** (adapted from [obra/superpowers](https://github.com/obra/superpowers), MIT):
- `brainstorming` — Socratic design refinement before planning
- `test-driven-development` — RED-GREEN-REFACTOR; tests before implementation
- `subagent-driven-development` — fresh subagent per task + two-stage review
- `systematic-debugging` — 4-phase root cause process
- `verification-before-completion` — evidence before claims; run the command, then report
- `requesting-code-review` — how to dispatch a reviewer with proper context
- `receiving-code-review` — technical evaluation of feedback, not performative agreement
- `using-git-worktrees` — isolated workspace per feature (detect, create, verify)
- `finishing-a-development-branch` — merge / PR / keep / discard decision workflow

**Domain skills** (Django/DRF-specific):
- `django-models`, `drf-serializers`, `drf-viewsets`, `drf-permissions`,
  `drf-auth`, `drf-testing`, `drf-pagination`, `drf-throttling`,
  `celery-tasks`, `git-workflow`
- `django-orm-queries` — Q, F, annotations, subqueries, prefetch, bulk operations
- `django-signals` — when to use signals vs methods, anti-patterns, testing
- `django-admin` — list_display, inlines, actions, permission scoping, autocomplete
- `pytest-django` — fixtures, conftest.py, parametrize, marks, on_commit testing
- `factory-boy` — SubFactory, Sequence, LazyAttribute, post-generation, traits
- `drf-spectacular` — @extend_schema, OpenAPI generation, error response docs
- `caching-strategy` — cache key design, invalidation, stampede prevention, TTL
- `data-migrations` — RunPython, idempotency, batched processing, downtime-free strategy
- `playwright-e2e-testing` — browser E2E via Playwright MCP, test strategy selection, visual evidence

The process skills are advisory; they do not hard-block the way the
upstream Superpowers hooks do. The user can override.

## Context Handoff

Multi-agent runs persist intermediate artifacts in
`contexts/{feature-name}/`:

```
contexts/user-profile-endpoint/
├── 00-orchestrator-log.md
├── 01-plan.md
├── 02-review-of-plan.md
├── 03-implementation.md
├── 04-test-results.md
├── 05-final-review.md
└── 06-documentation.md
```

Never delete prior files - preserve the audit chain. See `contexts/README.md`.

## Quick Start

1. Populate `project/` with your Django application.
2. From Claude Code:
   - `/plan <task>` to get an implementation plan.
   - `/full-cycle <task>` to run plan -> review -> implement -> test -> review -> document.
3. From opencode:
   - Same slash commands - see `.opencode/command/`.

## Extending

- Add a new agent: create `agents/<name>.md` and the matching command files in
  both `.claude/commands/` and `.opencode/command/`. Register it in `AGENTS.md`.
- Add a new rule: create `rules/NN-<topic>.md` with the next number. Reference
  it in `AGENTS.md` if it changes the always-on read order.
- Add a new skill: create `skills/<name>/SKILL.md` with a "When to Load" section.
- Add a new workflow: create `workflows/<name>.md`. Reference it in `AGENTS.md`.

## License

Provided as-is for use within your projects. Adapt freely.