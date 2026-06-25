# Contexts Directory

This directory holds intermediate artifacts passed between agents during multi-agent workflows.

## Structure

Each workflow run creates a subdirectory named after the feature (kebab-case):

```
contexts/
└── user-profile-endpoint/
    ├── 00-orchestrator-log.md     # Step-by-step log
    ├── 01-plan.md                  # Planner output
    ├── 02-review-of-plan.md        # Reviewer verdict on plan
    ├── 03-implementation.md        # Implementer notes
    ├── 04-test-results.md          # Tester output
    ├── 05-final-review.md          # Reviewer verdict on code
    └── 06-documentation.md         # Documenter summary
```

## Per-Workflow Numbering

The numbers above reflect `full-development.md`. Other workflows reuse the same
numbering scheme but emit only the files their steps produce:

| Workflow | Files emitted |
|---|---|
| full-development | 00, 01, 02, 03, 04, 05, 06 |
| feature-addition | 00, 01, 03, 04, 05, 06 (skip 02 if plan is small) |
| bug-fix | 00, 01-diagnosis, 02-review-of-diagnosis, 03-regression-test, 04-fix, 05-test-results |
| refactor | 00, 01-audit, 02-refactor, 03-test-results, 04-final-review |
| hotfix | 00, 01-diagnosis, 02-fix, 03-test-results |

When a workflow's step name diverges from the default (e.g. `01-diagnosis.md`
instead of `01-plan.md`), use the name specified in that workflow file.

## Handoff Protocol

1. Orchestrator creates the directory and `00-orchestrator-log.md`.
2. Each agent writes its output to the next numbered file.
3. The next agent reads the prior file(s) listed in the workflow.
4. If a step loops, append `-v2`, `-v3`, etc.
5. Never delete prior files - preserve the audit chain.

## Reading Order

When picking up a workflow mid-stream, read `00-orchestrator-log.md` first to see which steps completed and what the latest state is.