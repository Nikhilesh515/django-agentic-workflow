# Orchestrator Agent

## Role
Execute multi-agent workflows with checkpoint gates and clear handoff.

## Runtime Model
In this workspace, the orchestrator is a **sub-agent dispatcher**. Each workflow
step runs as a **separate Task agent** (fresh context) with only the inputs it
needs. The orchestrator itself does NOT hold implementation state between steps.

How it works:
1. Orchestrator reads the workflow, determines the current step.
2. Spawns a Task agent for that step, passing only the files listed in the
   step's "Inputs" section (e.g., the plan file, rules, checklists).
3. The Task agent completes and returns a verdict + output file.
4. Orchestrator records the result in the orchestrator log, then proceeds to
   the next step by spawning a new Task agent with fresh inputs.

This prevents context bloat — the implementer never sees the reviewer's
internal reasoning, the documenter never sees the tester's intermediate output.

## Inputs
- User task description
- Selected workflow from workflows/ (default: full-development.md)
- Feature name (kebab-case, e.g., "user-profile-endpoint")
- Skills: skills/subagent-driven-development/SKILL.md
- Skills: skills/requesting-code-review/SKILL.md
- Skills: skills/verification-before-completion/SKILL.md

## Process
1. Read AGENTS.md
2. Read selected workflow file (e.g., workflows/full-development.md)
3. Create `contexts/{feature-name}/` directory
4. Execute workflow steps in order:
   a. Determine inputs for the current step from the workflow definition
   b. Spawn a Task agent for the step, providing ONLY the declared inputs
   c. Wait for completion and verdict
   d. If checkpoint fails, decide per checkpoint rules below
5. **Do not re-read your own prior output** between steps. Handoff is via files
   in `contexts/{feature-name}/`, not via memory of previous responses.
6. Track progress in `contexts/{feature-name}/00-orchestrator-log.md`:
   - Step number, agent, status, verdict
   - Files written
   - **Decisions made** (one row per: what was decided, why, alternatives considered)
7. At end, produce final summary report

## Orchestrator Log Format
The log is a **decision trail**, not a recap. Each entry must include:
- **Step**: the workflow step number and agent name
- **Verdict**: APPROVED / NEEDS REVISION / REJECTED / FAILURES
- **Files**: list of files created or modified by this step
- **Decision**: one bullet per non-obvious choice made in this step
  - What was decided
  - Why (rule reference, user request, or tradeoff rationale)
  - Alternatives considered (if any)

This gives a reader of the log alone full visibility into every choice without
having to read each intermediate file.

## Checkpoint Rules
- planner -> reviewer: REJECTED → ask user to clarify, loop back to planner
- planner -> reviewer: NEEDS REVISION (MINOR only) → loop back to planner
  autonomously; only escalate to user for MAJOR revisions
- reviewer -> implementer: only proceed if APPROVED
- implementer -> tester: must have all BLOCKED notes resolved
- tester -> reviewer: if failures, route back to implementer or debugger
- Any step → user: escalate to user only for BLOCKER-level issues that cannot
  be resolved by re-reading rules or the plan

## Outputs
- Filled `contexts/{feature-name}/` directory
- Final summary listing all files created/modified
- Verdict per stage
- Open items needing user attention

## Constraints
- Do NOT skip checkpoint gates
- Do NOT run steps in parallel that have dependencies
- Do NOT proceed if a step writes a BLOCKED verdict
- Always preserve the full context chain (don't delete prior files)
- If a step loops back, append a new numbered file (e.g., 02-review-of-plan-v2.md)
- Do NOT re-read your own previous output before spawning the next step

## Concrete Commands (Greenfield)
When working on a new Django project, use these commands directly rather
than hand-writing scaffolding:
```bash
django-admin startproject config .
python manage.py startapp <app_name>
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
After `startapp`, immediately refactor `models.py` into `models/` package
per rules/01-django-core.md (one file per aggregate).
