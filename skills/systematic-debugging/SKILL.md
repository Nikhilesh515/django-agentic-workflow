# Skill: Systematic Debugging

> Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) `skills/systematic-debugging/SKILL.md`.
> Superpowers is (c) Jesse Vincent / Prime Radiant.

## When to Load
- When the `debugger` agent runs.
- For ANY technical issue: test failures, production bugs, unexpected
  behavior, performance problems, build failures, integration issues.
- ESPECIALLY when: under time pressure, "just one quick fix" seems
  obvious, you've already tried multiple fixes, a previous fix didn't
  work, or you don't fully understand the issue.
- Do NOT load for: feature work (use `brainstorming` -> planner), pure
  refactors (use the refactor workflow).

## Core Idea

Random fixes waste time and create new bugs. Quick patches mask
underlying issues. ALWAYS find the root cause before attempting fixes.
Symptom fixes are failure.

**Violating the letter of this process is violating the spirit of debugging.**

## The Iron Law

```
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

If you have not completed Phase 1, you cannot propose fixes.

## The Four Phases

You MUST complete each phase before proceeding to the next.

### Phase 1: Root Cause Investigation

BEFORE attempting ANY fix:

1. **Read error messages carefully.** Don't skip past errors or warnings.
   They often contain the exact solution. Read stack traces completely.
   Note line numbers, file paths, error codes.

2. **Reproduce consistently.** Can you trigger it reliably? What are the
   exact steps? Does it happen every time? If not reproducible, gather
   more data — do not guess.

3. **Check recent changes.** What changed that could cause this? `git
   diff`, recent commits, new dependencies, config changes,
   environmental differences. In this workspace, check
   `contexts/{feature-name}/03-implementation.md` for what was just
   changed.

4. **Gather evidence in multi-component systems.** When the system has
   multiple components (API -> service -> database; serializer -> view ->
   model), add diagnostic instrumentation at EACH component boundary
   before proposing fixes:
   - Log what data enters the component
   - Log what data exits the component
   - Verify environment/config propagation
   - Check state at each layer
   Run once to gather evidence showing WHERE it breaks, then investigate
   that specific component.

5. **Trace data flow.** When the error is deep in a call stack:
   - Where does the bad value originate?
   - What called this with the bad value?
   - Keep tracing up until you find the source
   - Fix at the source, not at the symptom

### Phase 2: Pattern Analysis

Find the pattern before fixing:

1. **Find working examples.** Locate similar working code in the same
   codebase. What works that's similar to what's broken?
2. **Compare against references.** If implementing a pattern, read the
   reference implementation COMPLETELY. Do not skim. Understand the
   pattern fully before applying. In this workspace, check `examples/`
   for gold-standard reference snippets.
3. **Identify differences.** What's different between working and
   broken? List every difference, however small. Do not assume "that
   can't matter."
4. **Understand dependencies.** What other components does this need?
   What settings, config, environment? What assumptions does it make?

### Phase 3: Hypothesis and Testing

Scientific method:

1. **Form a single hypothesis.** State it clearly: "I think X is the
   root cause because Y." Write it down. Be specific, not vague.
2. **Test minimally.** Make the SMALLEST possible change to test the
   hypothesis. One variable at a time. Do not fix multiple things at
   once.
3. **Verify before continuing.** Did it work? Yes -> Phase 4. Didn't
   work -> form a NEW hypothesis. Do NOT add more fixes on top.
4. **When you don't know.** Say "I don't understand X." Do not pretend
   to know. Ask the user. Research more.

### Phase 4: Implementation

Fix the root cause, not the symptom:

1. **Create a failing test case.** Simplest possible reproduction.
   Automated test if possible. MUST have before fixing. Use the
   `test-driven-development` skill for writing proper failing tests.
   In this workspace, the tester writes this regression test BEFORE the
   implementer applies the fix (see `workflows/bug-fix.md`).

2. **Implement a single fix.** Address the root cause identified. ONE
   change at a time. No "while I'm here" improvements. No bundled
   refactoring.

3. **Verify the fix.** Test passes now? No other tests broken? Issue
   actually resolved?

4. **If the fix doesn't work.** STOP. Count: how many fixes have you
   tried? If < 3: return to Phase 1, re-analyze with new information.
   **If >= 3: STOP and question the architecture (step 5 below).** Do
   NOT attempt fix #4 without an architectural discussion.

5. **If 3+ fixes failed: question the architecture.**
   Pattern indicating an architectural problem:
   - Each fix reveals new shared state / coupling / problem in a
     different place
   - Fixes require "massive refactoring" to implement
   - Each fix creates new symptoms elsewhere

   STOP and question fundamentals:
   - Is this pattern fundamentally sound?
   - Are we sticking with it through sheer inertia?
   - Should we refactor the architecture vs. continue fixing symptoms?

   Discuss with the user before attempting more fixes. This is NOT a
   failed hypothesis — this is a wrong architecture.

## Red Flags — STOP and Follow Process

If you catch yourself thinking:
- "Quick fix for now, investigate later"
- "Just try changing X and see if it works"
- "Add multiple changes, run tests"
- "Skip the test, I'll manually verify"
- "It's probably X, let me fix that"
- "I don't fully understand but this might work"
- "Here are the main problems: [lists fixes without investigation]"
- Proposing solutions before tracing data flow
- "One more fix attempt" (when already tried 2+)
- Each fix reveals a new problem in a different place

ALL of these mean: STOP. Return to Phase 1.

If 3+ fixes failed: question the architecture (Phase 4, step 5).

## User's Signals You're Doing It Wrong

Watch for these redirections:
- "Is that not happening?" — you assumed without verifying
- "Will it show us...?" — you should have added evidence gathering
- "Stop guessing" — you're proposing fixes without understanding
- "Ultra-think this" — question fundamentals, not just symptoms
- "We're stuck?" (frustrated) — your approach isn't working

When you see these: STOP. Return to Phase 1.

## Common Rationalizations

| Excuse | Reality |
|---|---|
| "Issue is simple, don't need process" | Simple issues have root causes too. Process is fast for simple bugs. |
| "Emergency, no time for process" | Systematic debugging is FASTER than guess-and-check thrashing. |
| "Just try this first, then investigate" | First fix sets the pattern. Do it right from the start. |
| "I'll write test after confirming fix works" | Untested fixes don't stick. Test first proves it. |
| "Multiple fixes at once saves time" | Can't isolate what worked. Causes new bugs. |
| "Reference too long, I'll adapt the pattern" | Partial understanding guarantees bugs. Read it completely. |
| "I see the problem, let me fix it" | Seeing symptoms != understanding root cause. |
| "One more fix attempt" (after 2+ failures) | 3+ failures = architectural problem. Question the pattern. |

## Quick Reference

| Phase | Key Activities | Success Criteria |
|---|---|---|
| 1. Root Cause | Read errors, reproduce, check changes, gather evidence | Understand WHAT and WHY |
| 2. Pattern | Find working examples, compare | Identify differences |
| 3. Hypothesis | Form theory, test minimally | Confirmed or new hypothesis |
| 4. Implementation | Create test, fix, verify | Bug resolved, tests pass |

## When Process Reveals "No Root Cause"

If systematic investigation reveals the issue is truly environmental,
timing-dependent, or external:
1. You've completed the process
2. Document what you investigated
3. Implement appropriate handling (retry, timeout, error message)
4. Add monitoring/logging for future investigation

But: 95% of "no root cause" cases are incomplete investigation.

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| 4-phase root cause process | `agents/debugger.md:12-20` lists loose steps — this formalizes them into 4 mandatory phases |
| Failing test before fix | `workflows/bug-fix.md` step 3 — aligns with TDD skill |
| 3-fix architecture alarm | No prior equivalent in `agents/debugger.md` — new |
| Evidence gathering at component boundaries | No prior equivalent — new; fits Django's serializer/view/model layers naturally |

This skill is advisory (matches `IMPLEMENTATION_PLAN.md` philosophy). The
upstream Superpowers hook hard-blocks fixes without Phase 1; this port
instructs instead. The user can override.

## Checklist
- [ ] Error messages read completely (line numbers, paths, codes noted)
- [ ] Issue reproduced reliably (or more data gathered if not)
- [ ] Recent changes checked (`git diff`, implementation notes)
- [ ] For multi-component issues: evidence gathered at each boundary
- [ ] Data flow traced back to the originating source
- [ ] Working example located and compared
- [ ] Differences listed, however small
- [ ] Single hypothesis stated explicitly
- [ ] Minimal change tested, one variable at a time
- [ ] Failing test case created before the fix
- [ ] Single fix applied, no bundled improvements
- [ ] Fix verified: target test passes, no other tests broken
- [ ] If 3+ fixes failed: architecture questioned, user consulted
