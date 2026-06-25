# Workflow: Hotfix (Production Emergency)

Fast-track pipeline. Minimize steps, prioritize speed.

## Sequence
1. **debugger** -> `01-diagnosis.md` (compressed)
2. **implementer** -> `02-fix.md` + code
3. **tester** -> `03-test-results.md` (smoke test only)
4. **Orchestrator summary** with deploy notes

## Constraints
- This workflow is an explicit, documented exception to the orchestrator
  checkpoint rules in `agents/orchestrator.md`. The skipped gates (plan review,
  final code review) MUST be run post-deploy via `full-development.md`.
- Skip plan review (speed)
- Skip final code review (post-deploy)
- Tests must still run, but coverage check deferred
- Mark commits with `hotfix:` prefix
- After deploy, schedule full review using `full-development.md`