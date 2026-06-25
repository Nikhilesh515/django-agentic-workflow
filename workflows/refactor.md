# Workflow: Refactor

## Sequence
1. **reviewer (code audit)** -> `01-audit.md`
   - Identify what to refactor and why
   - Define "no behavior change" verification

2. **refactorer** -> `02-refactor.md` + code
   - Apply refactor in small steps
   - Tests must pass at every step

3. **tester** -> `03-test-results.md`
   - All existing tests still pass
   - No new tests required (behavior unchanged)

4. **reviewer (code)** -> `04-final-review.md`
   - Verdict on refactor

## Constraints
- Existing test suite is MANDATORY before refactor
- Never combine refactor with feature change
- Each step must keep tests green