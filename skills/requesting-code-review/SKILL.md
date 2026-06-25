# Skill: Requesting Code Review

> Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) `skills/requesting-code-review/SKILL.md`.
> Superpowers is (c) Jesse Vincent / Prime Radiant.

## When to Load
- After completing a task in `subagent-driven-development`.
- After completing a major feature.
- Before merging to `main` or `develop`.
- When stuck and a fresh perspective would help.
- Before refactoring (baseline check).
- Do NOT load for: trivial changes that don't need review, or when the
  reviewer agent is already explicitly invoked by a workflow step.

## Core Idea

Dispatch a code reviewer with precisely crafted context — never your
session's history. The reviewer gets the work product, not your thought
process. This keeps the reviewer focused and preserves your context for
continued work.

**Core principle: review early, review often.**

## When to Request Review

**Mandatory:**
- After each task in `subagent-driven-development`.
- After completing a major feature.
- Before merge to `main`.

**Optional but valuable:**
- When stuck (fresh perspective).
- Before refactoring (baseline check).
- After fixing a complex bug.

## How to Request

### 1. Get git SHAs
```bash
BASE_SHA=$(git rev-parse HEAD~1)  # or origin/develop, or the task's BASE commit
HEAD_SHA=$(git rev-parse HEAD)
```

### 2. Dispatch the reviewer
Dispatch a reviewer subagent (via the Task tool if available, or invoke
the `reviewer` agent via `agents/reviewer.md`) with:

- **DESCRIPTION**: brief summary of what you built.
- **PLAN_OR_REQUIREMENTS**: what it should do (from `01-plan.md` or the task brief).
- **BASE_SHA**: starting commit.
- **HEAD_SHA**: ending commit.
- **GLOBAL_CONSTRAINTS**: binding requirements copied verbatim from the
  plan's constraints section.

### 3. Act on feedback
- Fix Critical issues immediately.
- Fix Important issues before proceeding.
- Note Minor issues for later (record in the orchestrator log).
- Push back if the reviewer is wrong (with technical reasoning — see
  `skills/receiving-code-review/SKILL.md`).

## Example

```
[Just completed Task 2: Add order cancellation endpoint]

You: Requesting code review before proceeding.

BASE_SHA=$(git log --oneline | grep "Task 1" | head -1 | awk '{print $1}')
HEAD_SHA=$(git rev-parse HEAD)

[Dispatch reviewer with:
  DESCRIPTION: Added POST /api/v1/orders/{id}/cancel/ with 409 on shipped orders
  PLAN_OR_REQUIREMENTS: Task 2 from contexts/order-cancellation/01-plan.md
  BASE_SHA: a7981ec
  HEAD_SHA: 3df7661
  GLOBAL_CONSTRAINTS: error shape per rules/11-error-handling.md, throttled per rules/02-drf-standards.md]

[Reviewer returns]:
  Strengths: Clean architecture, real tests
  Issues:
    Important: Missing throttle on the cancel action
    Minor: Magic number for cancellation window
  Assessment: Ready to proceed after throttle fix

You: [Fix throttle, re-review, then continue to Task 3]
```

## Reviewer Prompt Construction

- Do NOT add open-ended directives ("check all uses", "run race tests if
  useful") without a concrete, task-specific reason.
- Do NOT ask the reviewer to re-run tests the implementer already ran —
  the implementer's report carries the test evidence.
- Do NOT pre-judge findings for the reviewer — never instruct the reviewer
  to ignore or not flag a specific issue. If you believe a finding would
  be a false positive, let the reviewer raise it and adjudicate in the
  review loop.
- The global-constraints block is the reviewer's attention lens. Copy
  binding requirements verbatim: exact values, exact formats, stated
  relationships ("same layout as X", "matches Y").
- Hand the reviewer its diff as a file (redirect `git diff BASE..HEAD` to
  a file in `contexts/{feature-name}/` and pass the path). The output
  never enters your own context, and the reviewer sees the commit list,
  stat summary, and full diff with context in one read.

## Integration with Workflows

| Workflow | Review timing |
|---|---|
| `subagent-driven-development` | After EACH task (per-task gate) + final whole-branch review |
| `full-development.md` | Step 2 (plan review) + step 5 (code review) |
| `feature-addition.md` | Step 4 (code review) |
| `bug-fix.md` | Step 2 (diagnosis review) + step 4 (code review via tester) |
| `refactor.md` | Step 1 (audit) + step 4 (final review) |
| `hotfix.md` | Skipped (post-deploy only) |

## Red Flags — Never

- Skip review because "it's simple."
- Ignore Critical issues.
- Proceed with unfixed Important issues.
- Argue with valid technical feedback (see `receiving-code-review` instead).
- Tell the reviewer what not to flag.
- Dispatch a reviewer without a diff file (generate it first).

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Review dispatch patterns | `agents/reviewer.md` defines the reviewer; this skill defines how to CALL it with proper context |
| Diff-as-file handoff | Pairs with `skills/subagent-driven-development/SKILL.md` file-handoff pattern |
| Two-stage review | Aligns with `subagent-driven-development` (spec compliance + code quality) |

This skill is advisory. It does not auto-dispatch reviewers; the user or
orchestrator triggers it.

## Checklist
- [ ] BASE_SHA and HEAD_SHA recorded
- [ ] Diff generated to a file (not pasted inline)
- [ ] Reviewer dispatched with description, requirements, diff path, global constraints
- [ ] No pre-judged findings or "do not flag" instructions in the prompt
- [ ] Critical findings fixed before proceeding
- [ ] Important findings fixed before proceeding
- [ ] Minor findings recorded in the orchestrator log for later triage
- [ ] Re-review dispatched after fixes (not skipped)
