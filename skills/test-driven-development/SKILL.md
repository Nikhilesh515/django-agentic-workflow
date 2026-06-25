# Skill: Test-Driven Development (TDD)

> Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) `skills/test-driven-development/SKILL.md`.
> Superpowers is (c) Jesse Vincent / Prime Radiant.

## When to Load
- Before writing ANY implementation code — for new features, bug fixes,
  refactors, and behavior changes alike.
- When the `tester` or `implementer` agent runs.
- When fixing a bug (write the failing test first, then the fix).
- Do NOT load for: throwaway prototypes, generated code, or config-only
  changes (ask the user before skipping).

## Core Idea

Write the test first. Watch it fail. Write minimal code to pass. Refactor.
**If you did not watch the test fail, you do not know if it tests the right
thing.**

In this workspace, the default workflow writes tests AFTER implementation
(`tester` is step 4 of `full-development.md`). This skill is the
methodology the `tester` and `implementer` agents should follow within
their steps: the tester writes failing tests from `01-plan.md`, watches
them fail, then the implementer writes minimal code to pass them. For
bug-fix workflows, the tester writes the regression test before the
implementer applies the fix.

## The Iron Law

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

Wrote code before the test? Delete it. Start over. No exceptions:
- Don't keep it as "reference"
- Don't "adapt" it while writing tests
- Don't look at it
- Delete means delete

Implement fresh from tests. Period.

## Red-Green-Refactor

1. **RED — Write one failing test**
   - One behavior per test
   - Clear name describing the behavior
   - Real code, no mocks unless unavoidable
   - In this workspace: `test_<action>_<scenario>_<expected_result>` per
     `rules/05-testing.md:18`, using `APITestCase` per `rules/05-testing.md:21`

2. **Verify RED — MANDATORY, never skip**
   Run the test. Confirm:
   - It FAILS (not errors)
   - The failure message is the expected one
   - It fails because the feature is missing (not a typo or import error)
   If it passes immediately, you are testing existing behavior — fix the
   test. If it errors, fix the error and re-run until it fails correctly.

3. **GREEN — Write the minimal code to pass**
   Simplest code that makes the test pass. Do not add features, do not
   refactor other code, do not "improve" beyond the test. YAGNI.

4. **Verify GREEN — MANDATORY**
   Run the test. Confirm:
   - It passes
   - Other tests still pass
   - Output is pristine (no errors, no warnings)
   If it fails, fix the code, not the test.

5. **REFACTOR — Only after green**
   Remove duplication, improve names, extract helpers. Keep tests green.
   Do not add behavior.

6. **Repeat** — next failing test for the next increment of behavior.

## Why Order Matters

Tests written AFTER code pass immediately. Passing immediately proves
nothing — the test might test the wrong thing, might test the
implementation rather than the behavior, might miss edge cases you forgot.
Test-first forces you to see the test fail, proving it actually tests
something.

- "I'll write tests after to verify it works" -> tests-after answer "what
  does this do?" Tests-first answer "what SHOULD this do?" You test what
  you built, not what's required.
- "Deleting X hours of work is wasteful" -> sunk cost fallacy. Keeping
  unverified code is technical debt.
- "TDD is dogmatic, I'm being pragmatic" -> TDD IS pragmatic: it finds
  bugs before commit (faster than debugging after), prevents regressions,
  documents behavior, and enables refactoring. "Pragmatic" shortcuts =
  debugging in production = slower.

## Good Tests

| Quality | Good | Bad |
|---|---|---|
| Minimal | One thing; "and" in the name? Split it. | `test_validates_email_and_domain_and_whitespace` |
| Clear | Name describes behavior | `test_1` |
| Intent | Demonstrates desired API | Obscures what code should do |

## Common Rationalizations

| Excuse | Reality |
|---|---|
| "Too simple to test" | Simple code breaks. Test takes 30 seconds. |
| "I'll test after" | Tests passing immediately prove nothing. |
| "Already manually tested" | Ad-hoc. No record, can't re-run. |
| "Deleting is wasteful" | Sunk cost. Keeping unverified code is debt. |
| "Keep as reference, write tests first" | You'll adapt it. That's testing after. Delete. |
| "Need to explore first" | Fine. Throw away exploration, start with TDD. |
| "Test hard = design unclear" | Listen to the test. Hard to test = hard to use. |
| "TDD will slow me down" | TDD is faster than debugging. |
| "Existing code has no tests" | You're improving it. Add tests for existing code. |

## Red Flags — STOP and Start Over

- Code written before the test
- Test written after implementation
- Test passes immediately
- Can't explain why the test failed
- Tests added "later"
- Rationalizing "just this once"
- "Keep as reference" or "adapt existing code"
- "Already spent X hours, deleting is wasteful"
- "TDD is dogmatic, I'm being pragmatic"
- "This is different because..."

All of these mean: delete the code, start over with TDD.

## Bug Fix Example

**Bug:** Empty email accepted.

**RED**
```python
def test_submit_form_rejects_empty_email_returns_error(self):
    serializer = FormSerializer(data={"email": ""})
    self.assertFalse(serializer.is_valid())
    self.assertIn("email", serializer.errors)
```

**Verify RED**
```
FAIL: KeyError 'email' (feature missing)
```

**GREEN**
```python
def validate_email(self, value):
    if not value.strip():
        raise serializers.ValidationError("Email required.")
    return value
```

**Verify GREEN**
```
PASS
```

**REFACTOR** — extract shared validation if more fields need it.

## When Stuck

| Problem | Solution |
|---|---|
| Don't know how to test | Write the wished-for API. Write the assertion first. Ask the user. |
| Test too complicated | Design too complicated. Simplify the interface. |
| Must mock everything | Code too coupled. Use dependency injection. |
| Test setup huge | Extract helpers. Still complex? Simplify the design. |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Tests-first ordering | `tester` was step 4 of `full-development.md` (after impl) — this skill prescribes the opposite order within those steps |
| Regression test before fix | `workflows/bug-fix.md` step 3 has implementer "add regression test" — should be tester writing it first |
| Per-test naming | Aligns with `rules/05-testing.md:18` (`test_<action>_<scenario>_<expected_result>`) |
| `APITestCase` / `APIClient` | Aligns with `rules/05-testing.md:21-23` |

This skill is advisory (matches `IMPLEMENTATION_PLAN.md` philosophy). The
upstream Superpowers hook *deletes* code written before tests; this port
does not enforce that — it instructs. The user can override.

## Verification Checklist
- [ ] Every new function/method has a test
- [ ] Watched each test fail before implementing
- [ ] Each test failed for the expected reason (feature missing, not typo)
- [ ] Wrote minimal code to pass each test
- [ ] All tests pass
- [ ] Output pristine (no errors, no warnings)
- [ ] Tests use real code (mocks only if unavoidable)
- [ ] Edge cases and errors covered
