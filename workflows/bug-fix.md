# Workflow: Bug Fix

## Sequence
1. **debugger** -> `01-diagnosis.md`
   - Inputs: bug report, error log, or failing test
   - Skill: skills/systematic-debugging/SKILL.md (4-phase root cause)
   - Output: root cause + fix proposal

2. **reviewer (diagnosis)** -> `02-review-of-diagnosis.md`
   - Verdict: APPROVED / NEEDS REVISION
   - On APPROVED, continue

3. **tester** -> `03-regression-test.md`
   - Writes failing regression test reproducing the bug (RED)
   - Skill: skills/test-driven-development/SKILL.md
   - Test MUST fail for the expected reason before proceeding

4. **implementer** -> `04-fix.md` + code
   - Applies minimal fix to make the regression test pass (GREEN)
   - Skill: skills/test-driven-development/SKILL.md
   - No "while I'm here" improvements

5. **tester** -> `05-test-results.md`
   - Confirms regression test now passes
   - Confirms no regressions in the full suite
   - Step 0: asks user for test strategy (existing / Playwright MCP / both)
     - If Playwright MCP selected but tools unavailable: informs user, falls back
   - Skill: skills/verification-before-completion/SKILL.md

6. **Orchestrator summary**

## Use When
- Production bug
- Failing test
- Reported defect