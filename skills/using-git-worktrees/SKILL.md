# Skill: Using Git Worktrees

> Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) `skills/using-git-worktrees/SKILL.md`.
> Superpowers is (c) Jesse Vincent / Prime Radiant.

## When to Load
- Before starting feature work that needs isolation from the current workspace.
- Before executing an implementation plan with `subagent-driven-development`.
- When you want parallel features/experiments to not clobber each other.
- Do NOT load for: hotfixes on the main branch (use `workflows/hotfix.md`),
  or when the working tree is already clean and the task is a single commit.

## Core Idea

Ensure work happens in an isolated workspace. Detect existing isolation
first. Then use native worktree tools (if available in the harness). Fall
back to manual git worktrees only when no native tool is available. Never
fight the harness.

## Step 0: Detect Existing Isolation

Before creating anything, check if you are already in an isolated workspace.

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

**Submodule guard:** `GIT_DIR != GIT_COMMON` is also true inside git
submodules. Before concluding "already in a worktree," verify you are not
in a submodule:
```bash
git rev-parse --show-superproject-working-tree 2>/dev/null
```

- If `GIT_DIR != GIT_COMMON` (and not a submodule): you are already in a
  linked worktree. Skip to Step 2 (Project Setup). Do NOT create another
  worktree.
- If `GIT_DIR == GIT_COMMON` (or in a submodule): you are in a normal repo
  checkout. Proceed to Step 1.

If you are NOT already isolated, ask for consent before creating a
worktree: "Would you like me to set up an isolated worktree? It protects
your current branch from changes." Honor any existing declared preference
without asking. If the user declines, work in place and skip to Step 2.

## Step 1: Create Isolated Workspace

### 1a. Native Worktree Tools (preferred)

If the harness provides a native worktree tool (e.g., `EnterWorktree`,
`WorktreeCreate`, a `/worktree` command, or a `--worktree` flag), use it
and skip to Step 2. Native tools handle directory placement, branch
creation, and cleanup automatically. Using `git worktree add` when you
have a native tool creates phantom state your harness cannot manage.

### 1b. Git Worktree Fallback

Only use this if Step 1a does not apply.

**Directory selection** (priority order):
1. Check for a declared worktree directory preference. If the user has
   specified one, use it without asking.
2. Check for an existing project-local worktree directory:
   ```bash
   ls -d .worktrees 2>/dev/null     # Preferred (hidden)
   ls -d worktrees 2>/dev/null      # Alternative
   ```
   If found, use it. If both exist, `.worktrees` wins.
3. Default to `.worktrees/` at the project root.

**Safety verification** (project-local directories only):
```bash
git check-ignore -q .worktrees 2>/dev/null || git check-ignore -q worktrees 2>/dev/null
```
If NOT ignored: add to `.gitignore`, commit the change, then proceed.
This prevents accidentally committing worktree contents to the repository.

**Create the worktree:**
```bash
path="$LOCATION/$BRANCH_NAME"
git worktree add "$path" -b "$BRANCH_NAME"
cd "$path"
```

**Sandbox fallback:** If `git worktree add` fails with a permission error,
tell the user the sandbox blocked worktree creation and you are working in
the current directory instead. Then run setup and baseline tests in place.

## Step 2: Project Setup

Auto-detect and run appropriate setup:
```bash
# Python (this workspace's stack)
if [ -f requirements.txt ]; then pip install -r requirements.txt; fi
if [ -f pyproject.toml ]; then poetry install; fi
```

## Step 3: Verify Clean Baseline

Run tests to ensure the workspace starts clean:
```bash
pytest
```
- If tests fail: report failures, ask whether to proceed or investigate.
- If tests pass: report ready.

### Report
```
Worktree ready at <full-path>
Tests passing (<N> tests, 0 failures)
Ready to implement <feature-name>
```

## Quick Reference

| Situation | Action |
|---|---|
| Already in linked worktree | Skip creation (Step 0) |
| In a submodule | Treat as normal repo (Step 0 guard) |
| Native worktree tool available | Use it (Step 1a) |
| No native tool | Git worktree fallback (Step 1b) |
| `.worktrees/` exists | Use it (verify ignored) |
| Neither exists | Default `.worktrees/` |
| Directory not ignored | Add to `.gitignore` + commit |
| Permission error on create | Sandbox fallback, work in place |
| Tests fail during baseline | Report failures + ask |

## Common Mistakes

- **Fighting the harness**: using `git worktree add` when the platform
  already provides isolation. Fix: Step 0 detects existing isolation;
  Step 1a defers to native tools.
- **Skipping detection**: creating a nested worktree inside an existing
  one. Fix: always run Step 0 before creating anything.
- **Skipping ignore verification**: worktree contents get tracked, pollute
  git status. Fix: always use `git check-ignore` before creating a
  project-local worktree.
- **Proceeding with failing tests**: cannot distinguish new bugs from
  pre-existing issues. Fix: report failures, get explicit permission to
  proceed.

## Red Flags — Never

- Create a worktree when Step 0 detects existing isolation.
- Use `git worktree add` when you have a native worktree tool.
- Skip Step 1a by jumping straight to Step 1b.
- Create a worktree without verifying it is ignored (project-local).
- Skip baseline test verification.
- Proceed with failing tests without asking.

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Workspace isolation | No prior equivalent — this workspace had no isolation story |
| Pair with subagent-driven-development | `skills/subagent-driven-development/SKILL.md` recommends isolation before dispatching per-task subagents |
| Branch naming | Aligns with `rules/08-git.md:3-9` (feature/bugfix/hotfix branches) |

This skill is advisory. It does not auto-create worktrees without user
consent. The `.worktrees/` directory is already in `.gitignore`.

## Checklist
- [ ] Step 0: existing isolation detected (or confirmed absent)
- [ ] Step 1a: native tool used if available; else Step 1b
- [ ] Step 1b: directory selected per priority; `check-ignore` verified
- [ ] Step 2: project setup run (dependencies installed)
- [ ] Step 3: baseline tests pass (or failures reported and acknowledged)
- [ ] `.worktrees/` added to `.gitignore` if created
