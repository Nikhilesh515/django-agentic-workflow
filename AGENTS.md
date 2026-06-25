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
- Feature addition: workflows/feature-addition.md
- Bug fix: workflows/bug-fix.md
- Refactor: workflows/refactor.md
- Hotfix: workflows/hotfix.md

## Context Handoff
All multi-agent runs use `contexts/{feature-name}/` with numbered files (01-plan.md, 02-review-of-plan.md, 03-implementation.md, 04-test-results.md, 05-final-review.md, 06-documentation.md).

## Always-On Rules
Read in order: rules/00-global.md -> rules/14-ci-cd.md

## Skills (load on-demand)
- Before any feature work -> skills/brainstorming/SKILL.md
- Writing any implementation code -> skills/test-driven-development/SKILL.md
- Executing a plan with multiple tasks -> skills/subagent-driven-development/SKILL.md
- Any bug, test failure, or unexpected behavior -> skills/systematic-debugging/SKILL.md
- Before claiming work is complete -> skills/verification-before-completion/SKILL.md
- Requesting code review -> skills/requesting-code-review/SKILL.md
- Receiving code review feedback -> skills/receiving-code-review/SKILL.md
- Starting isolated feature work -> skills/using-git-worktrees/SKILL.md
- Finishing a development branch -> skills/finishing-a-development-branch/SKILL.md
- Working on models -> skills/django-models/SKILL.md
- Working on serializers -> skills/drf-serializers/SKILL.md
- Working on views/endpoints -> skills/drf-viewsets/SKILL.md
- Working on permissions -> skills/drf-permissions/SKILL.md
- Working on auth -> skills/drf-auth/SKILL.md
- Writing tests -> skills/drf-testing/SKILL.md
- Pagination concerns -> skills/drf-pagination/SKILL.md
- Rate limiting -> skills/drf-throttling/SKILL.md
- Async tasks -> skills/celery-tasks/SKILL.md
- Git operations -> skills/git-workflow/SKILL.md
- Complex ORM queries -> skills/django-orm-queries/SKILL.md
- Using or debugging signals -> skills/django-signals/SKILL.md
- Customizing Django admin -> skills/django-admin/SKILL.md
- Setting up or using pytest -> skills/pytest-django/SKILL.md
- Writing test factories -> skills/factory-boy/SKILL.md
- Generating OpenAPI schema -> skills/drf-spectacular/SKILL.md
- Implementing caching -> skills/caching-strategy/SKILL.md
- Writing data migrations -> skills/data-migrations/SKILL.md
- E2E browser testing via Playwright MCP -> skills/playwright-e2e-testing/SKILL.md

## Skills Attribution
The nine process skills (`brainstorming`, `test-driven-development`,
`subagent-driven-development`, `systematic-debugging`,
`verification-before-completion`, `requesting-code-review`,
`receiving-code-review`, `using-git-worktrees`,
`finishing-a-development-branch`) are adapted from
[obra/superpowers](https://github.com/obra/superpowers) (MIT) by Jesse
Vincent / Prime Radiant. They are advisory in this workspace.