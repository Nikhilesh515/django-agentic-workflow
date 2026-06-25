# Workflow: Full Development

End-to-end pipeline for a new feature. Use this for any non-trivial change.

## Pre-flight (mandatory before planning)

Before the planner runs, verify the environment is ready:
1. **Virtual environment**: create or activate an existing venv
2. **Dependencies**: install all deps in one pass from `requirements/` (no iterative `pip install`)
3. **Django scaffolding**: confirm `django-admin --version` succeeds; for greenfield, run `startproject` + `startapp` per `rules/00-global.md`
4. **Smoke test**: `python -c "import django; import rest_framework; import pytest"` — all imports pass
5. Record pre-flight results in `contexts/{feature-name}/00-pre-flight.md`

## Strategy Handshake (mandatory before planning)

The orchestrator must ask these 3 questions before invoking the planner:
1. **Scope**: What is the feature/change? Any boundaries or exclusions?
2. **User model**: Custom user model, or FK to `auth.User`?
3. **Test strategy**: Existing tests (pytest), Playwright MCP, or both?

The planner will add additional questions at decision points flagged in the plan
(see `agents/planner.md`). These 3 are non-negotiable for every run.

## Sequence

0. **brainstorming (optional)** -> `00-spec.md`
   - Skill: skills/brainstorming/SKILL.md
   - Socratic design refinement before planning
   - Skip for trivial changes; mandatory for non-trivial features
   - Output: validated design spec

1. **planner** -> `01-plan.md`
   - Inputs: user request, optional `00-spec.md`
   - Plan must include tier header (`## Tier: 1`, `2`, or `3`)
   - Plan must include `## Decision points` section
   - Output: complete implementation plan

2. **reviewer (plan)** -> `02-review-of-plan.md`
   - Inputs: `01-plan.md`
   - Verdict gate: APPROVED required to continue
   - On REJECTED: ask user to clarify, loop back to planner
   - On NEEDS REVISION: planner revises (write `01-plan-v2.md`)
   - Reviewer must not be the same instance that wrote the plan

3. **implementer** -> `03-implementation.md` + code
   - Inputs: `01-plan.md`, `02-review-of-plan.md`
   - Output: code in `project/`, notes in `03-implementation.md`
   - Self-checks: `checklists/pre-implementation.md`
   - Enforced: test-then-write per artifact (model test → model code → run →
     view test → view code → run); no batched verification at end

4. **tester** -> `04-test-results.md`
   - Inputs: `01-plan.md` (test plan), `03-implementation.md`
   - Step 0: asks user for test strategy (existing / Playwright MCP / both)
     - If Playwright MCP selected but tools unavailable: falls back to
       requests-based smoke tests (NOT a skipping stub); flags substitution
   - Output: test results (with screenshots + network evidence if E2E)
   - On failures: route to `debugger` or back to `implementer`

5. **reviewer (code)** -> `05-final-review.md`
   - Inputs: `03-implementation.md`, `04-test-results.md`, code diff
   - Verdict gate: APPROVED required to continue
   - On NEEDS REVISION: route back to `implementer`
   - Reviewer must not be the same instance that wrote the code

6. **documenter** -> `06-documentation.md` + updates to project/
   - Inputs: `03-implementation.md`, `05-final-review.md`
   - Output: docstrings, README updates, OpenAPI notes, dead code removed
   - Dead code removal must be documented in `06-documentation.md`

7. **Orchestrator summary** -> `00-orchestrator-log.md` final entry
   - List all files created/modified
   - List all decisions made across the run
   - State any open items

## Decision Log (alongside handoff files)
`contexts/{feature-name}/decisions.md` must be maintained throughout the run.
One bullet per non-obvious choice: what was decided, why, alternatives considered.
Referenced by the orchestrator log in its final summary.

## Logging Note
DRF and Django automatically log 4xx/5xx responses via the `django.request`
logger. The absence of explicit `logger.info(...)` calls in application code
is not a logging violation — see `rules/10-logging-observability.md` §Automatic
Django/DRF Logging. Reviewers should check the LOGGING dict config, not
per-view logger usage.

## Total Steps
6-7 agent invocations + 1 orchestrator wrap-up (brainstorming optional).

## Estimated Time
30-90 minutes depending on feature complexity.

## Use When
- Adding a new endpoint
- Adding a new model with API
- Implementing a new feature

## Don't Use When
- Single-line bug fix -> use `bug-fix.md`
- Pure refactor -> use `refactor.md`
- Production emergency -> use `hotfix.md`
