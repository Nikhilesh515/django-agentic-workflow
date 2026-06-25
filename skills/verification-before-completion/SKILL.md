# Skill: Verification Before Completion

> Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) `skills/verification-before-completion/SKILL.md`.
> Superpowers is (c) Jesse Vincent / Prime Radiant.

## When to Load
- Before claiming any work is complete, fixed, or passing.
- Before committing, creating a PR, or marking a task done.
- Before moving to the next task in a workflow.
- Before reporting success to the user.
- Do NOT load for: speculative discussion, mid-implementation narration,
  or asking clarifying questions (verification is for completion claims).

## Core Idea

Claiming work is complete without verification is dishonesty, not
efficiency. Evidence before claims, always.

**Violating the letter of this rule is violating the spirit of this rule.**

## The Iron Law

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

If you have not run the verification command in this message, you cannot
claim it passes.

## The Gate Function

Before claiming ANY status or expressing satisfaction:

1. **IDENTIFY**: What command proves this claim?
2. **RUN**: Execute the FULL command (fresh, complete).
3. **READ**: Full output, check exit code, count failures.
4. **VERIFY**: Does output confirm the claim?
   - If NO: state actual status with evidence.
   - If YES: state claim WITH evidence.
5. **ONLY THEN**: make the claim.

Skip any step = lying, not verifying.

## Common Failures

| Claim | Requires | Not Sufficient |
|---|---|---|
| Tests pass | Test command output: 0 failures | Previous run, "should pass" |
| Linter clean | Linter output: 0 errors | Partial check, extrapolation |
| Build succeeds | Build command: exit 0 | Linter passing, logs look good |
| Bug fixed | Test reproducing the original symptom: passes | Code changed, assumed fixed |
| Regression test works | Red-green cycle verified (fails without fix, passes with) | Test passes once |
| Migration is safe | `makemigrations --check` clean + dry-run reviewed | "Looks right" |
| Requirements met | Line-by-line checklist against plan | Tests passing |
| Agent completed | VCS diff shows changes | Agent reports "success" |

## Red Flags — STOP

- Using "should", "probably", "seems to"
- Expressing satisfaction before verification ("Great!", "Perfect!", "Done!")
- About to commit/push/PR without verification
- Trusting agent/subagent success reports without checking the diff
- Relying on partial verification
- Thinking "just this once"
- ANY wording implying success without having run verification

## Rationalization Prevention

| Excuse | Reality |
|---|---|
| "Should work now" | RUN the verification |
| "I'm confident" | Confidence != evidence |
| "Just this once" | No exceptions |
| "Linter passed" | Linter != tests != type check |
| "Agent said success" | Verify independently — check the diff, run the tests |
| "I'm tired" | Exhaustion is not an excuse |
| "Partial check is enough" | Partial proves nothing |
| "Different words so the rule doesn't apply" | Spirit over letter |

## Key Patterns

**Tests:**
```
[RUN pytest] [SEE: 34 passed, 0 failed] "All tests pass"
WRONG: "Should pass now" / "Looks correct"
```

**Regression tests (TDD red-green):**
```
Write test -> run (passes) -> revert fix -> run (MUST FAIL) -> restore fix -> run (passes)
WRONG: "I've written a regression test" (without red-green verification)
```

**Build / migrations:**
```
[RUN python manage.py makemigrations --check] [SEE: no changes] "Migrations clean"
WRONG: "Migrations should be fine"
```

**Requirements:**
```
Re-read 01-plan.md -> create checklist -> verify each item -> report gaps or completion
WRONG: "Tests pass, phase complete"
```

**Subagent delegation:**
```
Subagent reports success -> check git diff -> run tests -> report actual state
WRONG: trust subagent report
```

## When to Apply

ALWAYS before:
- ANY variation of success/completion claims
- ANY expression of satisfaction
- ANY positive statement about work state
- Committing, PR creation, task completion
- Moving to next task
- Delegating to subagents and receiving their reports

## Why This Matters

False completion claims cause:
- Trust breakdown ("I don't believe you")
- Undefined functions shipped (would crash in production)
- Missing requirements shipped (incomplete features)
- Time wasted on false completion -> redirect -> rework

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Evidence before claims | Extends `rules/00-global.md:26` ("Never silently swallow errors") to "never silently claim success" |
| Verification before completion | Aligns with `checklists/pre-implementation.md` and `checklists/pre-commit.md` but is stricter — requires fresh command output, not just checklist review |
| Subagent reports | Pairs with `skills/subagent-driven-development/SKILL.md` — the orchestrator must verify subagent claims, not trust them |
| Bug fixes | Pairs with `skills/systematic-debugging/SKILL.md` Phase 4 — verify the fix with a regression test |

This skill is advisory. It does not hard-block commits the way the
upstream Superpowers hook does; it instructs. The user can override.

## Checklist
- [ ] Verification command identified for every claim
- [ ] Command run fresh (not relying on prior output)
- [ ] Full output read, exit code checked, failures counted
- [ ] Claim stated WITH evidence (command + output summary)
- [ ] No "should", "probably", or "seems to" before verification
- [ ] Subagent reports verified independently (diff + tests)
- [ ] Regression tests verified via red-green cycle
- [ ] Requirements verified line-by-line against `01-plan.md`
