# Workflow: Full Development

End-to-end pipeline for a new feature. Use this for any non-trivial change.

## Sequence

0. **brainstorming (optional)** -> `00-spec.md`
   - Skill: skills/brainstorming/SKILL.md
   - Socratic design refinement before planning
   - Skip for trivial changes; mandatory for non-trivial features
   - Output: validated design spec

1. **planner** -> `01-plan.md`
   - Inputs: user request, optional `00-spec.md`
   - Output: complete implementation plan

2. **reviewer (plan)** -> `02-review-of-plan.md`
   - Inputs: `01-plan.md`
   - Verdict gate: APPROVED required to continue
   - On REJECTED: ask user to clarify, loop back to planner
   - On NEEDS REVISION: planner revises (write `01-plan-v2.md`)

3. **implementer** -> `03-implementation.md` + code
   - Inputs: `01-plan.md`, `02-review-of-plan.md`
   - Output: code in `project/`, notes in `03-implementation.md`
   - Self-checks: `checklists/pre-implementation.md`

4. **tester** -> `04-test-results.md`
   - Inputs: `01-plan.md` (test plan), `03-implementation.md`
   - Step 0: asks user for test strategy (existing / Playwright MCP / both)
     - If Playwright MCP selected but tools unavailable: informs user, falls back
   - Output: test results (with screenshots + network evidence if E2E)
   - On failures: route to `debugger` or back to `implementer`

5. **reviewer (code)** -> `05-final-review.md`
   - Inputs: `03-implementation.md`, `04-test-results.md`, code diff
   - Verdict gate: APPROVED required to continue
   - On NEEDS REVISION: route back to `implementer`

6. **documenter** -> `06-documentation.md` + updates to project/
   - Inputs: `03-implementation.md`, `05-final-review.md`
   - Output: docstrings, README updates, OpenAPI notes, summary in `06-documentation.md`

7. **Orchestrator summary** -> `00-orchestrator-log.md` final entry
   - List all files created/modified
   - State any open items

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