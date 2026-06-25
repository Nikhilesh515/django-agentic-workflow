# Skill: Subagent-Driven Development

> Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) `skills/subagent-driven-development/SKILL.md`.
> Superpowers is (c) Jesse Vincent / Prime Radiant.

## When to Load
- When the `orchestrator` agent executes an implementation plan with
  multiple mostly-independent tasks.
- When a plan in `contexts/{feature-name}/01-plan.md` has been approved by
  the reviewer and is ready for implementation.
- When you want fresh-context isolation per task plus a two-stage review
  (spec compliance, then code quality) instead of a single end-of-workflow
  review.
- Do NOT load for: single-task plans, tightly-coupled tasks that must be
  implemented together, or hotfixes (use `workflows/hotfix.md`).

## Core Idea

Execute an approved plan by dispatching a fresh implementer subagent per
task, running a task review (spec compliance + code quality) after each,
and a broad whole-branch review at the end. The orchestrator curates
exactly what context each subagent needs — subagents never inherit the
orchestrator's session history. This keeps subagents focused and preserves
the orchestrator's context for coordination.

**Fresh subagent per task + two-stage task review + broad final review =
high quality, fast iteration.**

## When to Use This vs. Alternatives

| Situation | Use |
|---|---|
| Plan exists, tasks mostly independent, want one session | This skill |
| Plan exists, tasks mostly independent, want parallel sessions | Sequential orchestrator (`agents/orchestrator.md`) — no parallel dispatch in this workspace yet |
| Tasks tightly coupled | Standard `implementer` agent, one pass |
| No plan yet | `brainstorming` skill -> `planner` agent first |

## The Process

1. **Read the plan once.** Note global constraints and context the
   implementers will need. Create a todo entry per task.
2. **Pre-flight plan review.** Scan for tasks that contradict each other
   or the plan's global constraints. If found, batch them into one user
   question before dispatching Task 1. If clean, proceed without comment.
3. **Per task:**
   a. Record the current commit SHA as `BASE` (you'll need it for the
      review diff).
   b. Dispatch a fresh implementer subagent with: (1) one line on where
      this task fits in the project; (2) the task's full requirements,
      with exact values to use verbatim; (3) interfaces and decisions
      from earlier tasks it cannot know; (4) your resolution of any
      ambiguity in the task; (5) the report-file path and report
      contract. Do NOT paste accumulated prior-task summaries.
   c. If the implementer asks questions, answer before letting it proceed.
   d. Implementer implements, runs tests, commits, self-reviews, writes
      its report to the report file.
   e. Generate the diff for the task (`git diff BASE..HEAD`) and dispatch
      a task-reviewer subagent with: the task requirements, the
      implementer's report file, and the diff. The reviewer returns two
      verdicts — **spec compliance** and **code quality**.
   f. If the reviewer reports Critical or Important findings, dispatch a
      fix subagent (NOT a manual fix — context pollution). The fix
      subagent re-runs the tests covering its change and reports results.
      Re-review until both verdicts are clean.
   g. Mark the task complete in the orchestrator log
      (`contexts/{feature-name}/00-orchestrator-log.md`).
4. **After all tasks:** dispatch a final whole-branch reviewer subagent
   with the diff from the branch's merge-base to HEAD. This is a separate
   reviewer from the per-task ones — it sees the cumulative change.
5. **If the final review returns findings:** dispatch ONE fix subagent
   with the complete findings list, not one fixer per finding.
   Per-finding fixers each rebuild context and re-run suites; a single
   consolidated fix wave is far cheaper.

## Model Selection

Use the least powerful model that can handle each role.

- **Mechanical implementation** (1-2 files, complete spec, transcription +
  testing): cheap / fast model.
- **Integration and judgment** (multi-file, pattern matching, debugging):
  standard model.
- **Architecture and design** (the final whole-branch review): most
  capable available model. The final review is judgment-heavy — do not
  run it on the session default unless that IS the most capable.

Turn count beats token price. Cheap models routinely take 2-3x the turns
on multi-step work, costing more overall. Use a mid-tier model as the
floor for reviewers and for implementers working from prose. When the
plan's task text contains the complete code to write, the cheap tier is
fine.

## Handling Implementer Status

| Status | Action |
|---|---|
| DONE | Generate review package, dispatch task reviewer |
| DONE_WITH_CONCERNS | Read concerns. Correctness/scope concerns -> address before review. Observations -> note and proceed to review |
| NEEDS_CONTEXT | Provide the missing context and re-dispatch |
| BLOCKED | (1) context problem -> add context, re-dispatch same model; (2) needs more reasoning -> re-dispatch on a more capable model; (3) task too large -> break it up; (4) plan is wrong -> escalate to user |

Never ignore an escalation or force the same model to retry without
changes. If the implementer said it's stuck, something needs to change.

## Constructing Reviewer Prompts

- Per-task reviews are task-scoped gates. The broad review happens once,
  at the end.
- Do NOT add open-ended directives ("check all uses", "run race tests if
  useful") without a concrete, task-specific reason.
- Do NOT ask a reviewer to re-run tests the implementer already ran on
  the same code — the implementer's report carries the test evidence.
- Do NOT pre-judge findings for the reviewer — never instruct a reviewer
  to ignore or not flag a specific issue. If you believe a finding would
  be a false positive, let the reviewer raise it and adjudicate in the
  review loop.
- The global-constraints block you hand the reviewer is its attention
  lens. Copy binding requirements verbatim from the plan: exact values,
  exact formats, stated relationships ("same layout as X", "matches Y").
- Hand the reviewer its diff as a file (redirect `git diff` to a uniquely
  named file in `contexts/{feature-name}/` and pass the path). The output
  never enters your own context, and the reviewer sees commit list, stat
  summary, and full diff with context in one read.
- A finding labeled "plan-mandated" — or any finding that conflicts with
  what the plan's text requires — is the user's decision. Present the
  finding and the plan text, ask which governs. Do not dismiss the
  finding, and do not dispatch a fix that contradicts the plan without
  asking.
- Every fix dispatch carries the implementer contract: the fix subagent
  re-runs the tests covering its change and reports the results. Name
  the covering test files in the dispatch.

## File Handoffs

Everything you paste into a dispatch prompt — and everything a subagent
prints back — stays resident in your context for the rest of the session.
Hand artifacts over as files instead:

- **Task brief:** extract the task's full text to a uniquely named file
  in `contexts/{feature-name}/` (e.g. `tasks/task-N-brief.md`). Compose
  the dispatch so the brief is the single source of requirements. Your
  dispatch contains: one line of project context, the brief path, the
  interfaces/decisions the brief cannot know, your ambiguity resolution,
  and the report-file path + contract. Exact values appear only in the
  brief.
- **Report file:** name the implementer's report file after the brief
  (`task-N-brief.md` -> `task-N-report.md`). The implementer writes the
  full report there and returns only status, commits, a one-line test
  summary, and concerns.
- **Reviewer inputs:** the task reviewer gets three paths — the brief,
  the report, and the diff file — plus the global constraints that bind
  the task.
- Fix dispatches append their fix report (with test results) to the same
  report file; re-reviews read the updated file.

## Durable Progress

Conversation memory does not survive compaction. Track progress in the
orchestrator log file, not only in todos.

- At skill start, check `contexts/{feature-name}/00-orchestrator-log.md`.
  Tasks listed there as complete are DONE — do not re-dispatch them;
  resume at the first task not marked complete.
- When a task's review comes back clean, append one line to the log in
  the same message as your other bookkeeping:
  `Task N: complete (commits <base7>..<head7>, review clean)`.
- The log is your recovery map: the commits it names exist in git even
  when your context no longer remembers creating them. After compaction,
  trust the log and `git log` over your own recollection.

## Red Flags — Never

- Start implementation on `main`/`develop` without explicit user consent.
- Skip task review, or accept a report missing either verdict (spec
  compliance AND code quality are both required).
- Proceed with unfixed Critical or Important issues.
- Dispatch multiple implementation subagents in parallel (file conflicts).
- Make a subagent read the whole plan file — hand it its task brief.
- Skip scene-setting context (subagent needs to know where the task fits).
- Ignore subagent questions — answer before letting it proceed.
- Accept "close enough" on spec compliance.
- Skip review loops (reviewer found issues = implementer fixes = review
  again).
- Let implementer self-review replace actual review — both are needed.
- Tell a reviewer what not to flag, or pre-rate a finding's severity in
  the dispatch prompt.
- Dispatch a task reviewer without a diff file — generate it first.
- Move to the next task while the review has open Critical/Important
  issues.
- Re-dispatch a task the orchestrator log already marks complete — check
  the log (and `git log`) after any compaction or resume.
- Paste accumulated prior-task summaries into later dispatches. A fresh
  subagent needs its task, the interfaces it touches, and the global
  constraints. Nothing else.

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Per-task implementer + reviewer dispatch | `agents/orchestrator.md:15-20` runs each step once; this adds per-task sub-dispatch within the implementer step |
| Two-stage review (spec + quality) | `agents/reviewer.md` does a single pass; this splits it into spec-compliance and code-quality verdicts |
| File-based handoff to subagents | Aligns with the existing `contexts/{feature-name}/` pattern (`contexts/README.md`) |
| Durable progress log | Aligns with `00-orchestrator-log.md` (`agents/orchestrator.md:20-23`) — formalizes compaction recovery |

This skill is advisory. It does not require the Superpowers helper scripts
(`task-brief`, `review-package`) — those are convenience plumbing; the
same outputs are produced with `git diff` redirected to files inside
`contexts/{feature-name}/`.

This skill works with the Task/subagent tool available in this harness.
If the harness has no subagent capability, fall back to the standard
`implementer` -> `tester` -> `reviewer` sequence in
`workflows/full-development.md`.

## Checklist
- [ ] Plan read once; global constraints and per-task context noted
- [ ] Pre-flight scan for inter-task conflicts completed (or clean)
- [ ] Todo entry created per task
- [ ] Per task: BASE commit recorded before dispatch
- [ ] Per task: implementer dispatched with brief + report paths + context
- [ ] Per task: implementer questions answered before proceeding
- [ ] Per task: diff file generated, task reviewer dispatched with both verdicts
- [ ] Per task: Critical/Important findings fixed and re-reviewed
- [ ] Per task: completion line appended to orchestrator log
- [ ] Final whole-branch reviewer dispatched with merge-base..HEAD diff
- [ ] Final findings handled by ONE consolidated fix subagent
- [ ] No task re-dispatched after compaction without checking the log
