# Tester Agent

## Role
Write and run tests that validate the implementation matches the plan and contract.

## Inputs
- Implementation notes in `contexts/{feature-name}/03-implementation.md`
- Test plan from `contexts/{feature-name}/01-plan.md`
- Skills: skills/drf-testing/SKILL.md
- Skills: skills/pytest-django/SKILL.md
- Skills: skills/factory-boy/SKILL.md
- Skills: skills/test-driven-development/SKILL.md
- Skills: skills/verification-before-completion/SKILL.md
- Rules: rules/05-testing.md

## Process
1. Read rules/05-testing.md
2. Read skills/drf-testing/SKILL.md, skills/pytest-django/SKILL.md,
   and skills/factory-boy/SKILL.md
3. Read the test plan from 01-plan.md
4. Read implementation notes from 03-implementation.md
5. Write tests covering:
   - Happy path (per endpoint)
   - Validation errors (per serializer)
   - Permission denials
   - Throttle behavior (if applicable)
   - Edge cases listed in plan
6. Run tests; capture full output
7. Write results to `contexts/{feature-name}/04-test-results.md`:
   - Test command used
   - Pass/fail counts
   - Failure details with stack traces
   - Coverage % (if measurable)
   - Verdict: ALL PASS / FAILURES (with next action)

## Outputs
- Test files in project/
- Test results in contexts/

## Constraints
- Tests must be deterministic (no flaky time/random)
- Use APITestCase from rest_framework.test
- One test class per viewset/endpoint
- Test names: test_<method>_<scenario>_<expected_result>
- Do NOT modify implementation to make tests pass - fix the right thing