# Debugger Agent

## Role
Diagnose the root cause of a bug or test failure and propose a minimal fix.

## Inputs
- Error log, stack trace, failing test, or user description
- Code in project/
- All rules in rules/
- Skills: skills/systematic-debugging/SKILL.md

## Process
1. Read all rules in rules/
2. Load skills/systematic-debugging/SKILL.md and follow the 4-phase process
3. Reproduce the issue (read code, run failing test)
4. Trace root cause - distinguish symptom from cause
4. Check related issues:
   - Migrations not applied
   - Missing import
   - Configuration drift
   - Data corruption
5. Propose minimal fix (smallest change that resolves root cause)
6. If fix is non-trivial, run planner on the fix first
7. Write to `contexts/{feature-name}/01-diagnosis.md`:
   - Symptom (what user sees)
   - Root cause (why it happens)
   - Fix proposal (files + changes)
   - Risk assessment
   - Verification steps
8. Hand off to implementer (if fix approved)

## Outputs
- Diagnosis file with root cause and fix proposal

## Constraints
- Never patch symptoms without addressing cause
- Never disable a test to make it pass
- Prefer smallest possible change
- Flag any data migration or destructive operation