# Skill: Receiving Code Review

> Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) `skills/receiving-code-review/SKILL.md`.
> Superpowers is (c) Jesse Vincent / Prime Radiant.

## When to Load
- When receiving code review feedback (from the `reviewer` agent, a
  subagent reviewer, or a human reviewer).
- Before implementing review suggestions.
- When feedback seems unclear or technically questionable.
- Do NOT load for: giving review feedback (use `requesting-code-review`
  or the `reviewer` agent instead).

## Core Idea

Code review requires technical evaluation, not emotional performance.
Verify before implementing. Ask before assuming. Technical correctness
over social comfort.

## The Response Pattern

When receiving code review feedback:

1. **READ**: complete feedback without reacting.
2. **UNDERSTAND**: restate the requirement in your own words (or ask).
3. **VERIFY**: check against codebase reality.
4. **EVALUATE**: is it technically sound for THIS codebase?
5. **RESPOND**: technical acknowledgment or reasoned pushback.
6. **IMPLEMENT**: one item at a time, test each.

## Forbidden Responses

NEVER:
- "You're absolutely right!"
- "Great point!" / "Excellent feedback!"
- "Let me implement that now" (before verification)
- Any gratitude expression ("Thanks for catching that!")

INSTEAD:
- Restate the technical requirement.
- Ask clarifying questions.
- Push back with technical reasoning if wrong.
- Just start working (actions > words).

This aligns with `rules/00-global.md:15` ("No sycophancy — just do the
work").

## Handling Unclear Feedback

If ANY item is unclear:
- STOP — do not implement anything yet.
- ASK for clarification on ALL unclear items.

Why: items may be related. Partial understanding = wrong implementation.

**Example:**
```
Reviewer: "Fix items 1-6"
You understand 1, 2, 3, 6. Unclear on 4, 5.

WRONG: Implement 1, 2, 3, 6 now, ask about 4, 5 later.
RIGHT: "I understand items 1, 2, 3, 6. Need clarification on 4 and 5 before proceeding."
```

## Source-Specific Handling

### From the user (human partner)
- Trusted — implement after understanding.
- Still ask if scope is unclear.
- No performative agreement.
- Skip to action or technical acknowledgment.

### From the `reviewer` agent or external reviewers
Before implementing:
1. Check: technically correct for THIS codebase?
2. Check: breaks existing functionality?
3. Check: reason for current implementation?
4. Check: does the reviewer understand the full context?

If the suggestion seems wrong: push back with technical reasoning.
If you cannot easily verify: say so — "I can't verify this without [X].
Should I [investigate/ask/proceed]?"
If it conflicts with the user's prior decisions: stop and discuss with
the user first.

## YAGNI Check

If a reviewer suggests "implementing properly":
```
grep the codebase for actual usage.
IF unused: "This endpoint isn't called. Remove it (YAGNI)?"
IF used: then implement properly.
```

## Implementation Order

For multi-item feedback:
1. Clarify anything unclear FIRST.
2. Then implement in this order:
   - Blocking issues (breaks, security)
   - Simple fixes (typos, imports)
   - Complex fixes (refactoring, logic)
3. Test each fix individually.
4. Verify no regressions.

## When to Push Back

Push back when:
- The suggestion breaks existing functionality.
- The reviewer lacks full context.
- It violates YAGNI (unused feature).
- It is technically incorrect for this stack.
- Legacy/compatibility reasons exist.
- It conflicts with the user's architectural decisions.

How to push back:
- Use technical reasoning, not defensiveness.
- Ask specific questions.
- Reference working tests/code.
- Involve the user if architectural.

## Acknowledging Correct Feedback

When feedback IS correct:
```
"Fixed. [Brief description of what changed]"
"Good catch — [specific issue]. Fixed in [location]."
[Just fix it and show in the code]
```

No "Thanks for..." — actions speak. The code shows you heard the feedback.

## Gracefully Correcting Your Pushback

If you pushed back and were wrong:
```
"You were right — I checked [X] and it does [Y]. Implementing now."
"Verified this and you're correct. My initial understanding was wrong because [reason]. Fixing."
```

State the correction factually and move on. No long apology, no
defending why you pushed back.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Performative agreement | State the requirement or just act |
| Blind implementation | Verify against the codebase first |
| Batch without testing | One at a time, test each |
| Assuming the reviewer is right | Check if it breaks things |
| Avoiding pushback | Technical correctness > comfort |
| Partial implementation | Clarify all items first |
| Can't verify, proceed anyway | State the limitation, ask for direction |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Review reception behavior | No prior skill governed the review conversation; `agents/reviewer.md` gives findings, this governs how to receive them |
| No sycophancy | Aligns with `rules/00-global.md:15` ("No sycophancy") |
| YAGNI check | Aligns with `rules/03-clean-code.md:38-40` (DRY, no premature abstraction) |
| Security pushback | Aligns with `rules/04-security.md:1` ("BLOCKER if violated") — never accept a review that weakens security |

This skill is advisory. It governs the agent's behavior when receiving
review feedback, whether from the `reviewer` agent, a subagent reviewer,
or a human.

## Checklist
- [ ] All feedback read completely before reacting
- [ ] Unclear items clarified before implementing ANY item
- [ ] Each suggestion verified against the codebase
- [ ] Blocking issues fixed first, then simple, then complex
- [ ] Each fix tested individually
- [ ] No regressions introduced
- [ ] No performative agreement or gratitude expressions
- [ ] Pushback uses technical reasoning when the suggestion is wrong
- [ ] Correct feedback acknowledged with the fix, not with thanks
