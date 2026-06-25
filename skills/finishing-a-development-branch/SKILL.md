# Skill: Finishing a Development Branch

> Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) `skills/finishing-a-development-branch/SKILL.md`.
> Superpowers is (c) Jesse Vincent / Prime Radiant.

## When to Load
- When implementation is complete and all tests pass.
- When you need to decide how to integrate the work (merge, PR, keep, discard).
- At the end of `full-development.md` or `subagent-driven-development`.
- Do NOT load for: hotfixes (use `workflows/hotfix.md` deploy notes), or
  when the work is not yet complete (tests still failing).

## Core Idea

Guide completion of development work by presenting clear options and
handling the chosen workflow.

**Verify tests -> detect environment -> present options -> execute choice
-> clean up.**

## The Process

### Step 1: Verify Tests

Before presenting options, verify tests pass:
```bash
pytest
```
- If tests fail: STOP. Report failures. Do not proceed to Step 2.
  "Tests failing (<N> failures). Must fix before completing."
- If tests pass: continue to Step 2.

### Step 2: Detect Environment

Determine workspace state before presenting options:
```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
```

| State | Menu | Cleanup |
|---|---|---|
| `GIT_DIR == GIT_COMMON` (normal repo) | Standard 4 options | No worktree to clean up |
| `GIT_DIR != GIT_COMMON`, named branch | Standard 4 options | Provenance-based (see Step 6) |
| `GIT_DIR != GIT_COMMON`, detached HEAD | Reduced 3 options (no merge) | No cleanup (externally managed) |

### Step 3: Determine Base Branch

```bash
git merge-base HEAD develop 2>/dev/null || git merge-base HEAD main 2>/dev/null
```
Or ask: "This branch split from `develop` — is that correct?"
See `rules/08-git.md:3-9` for branch model.

### Step 4: Present Options

**Normal repo and named-branch worktree — present exactly these 4 options:**
```
Implementation complete. What would you like to do?

1. Merge back to <base-branch> locally
2. Push and create a Pull Request
3. Keep the branch as-is (I'll handle it later)
4. Discard this work

Which option?
```

**Detached HEAD — present exactly these 3 options:**
```
Implementation complete. You're on a detached HEAD (externally managed workspace).

1. Push as new branch and create a Pull Request
2. Keep as-is (I'll handle it later)
3. Discard this work

Which option?
```

Do not add explanation — keep options concise.

### Step 5: Execute Choice

#### Option 1: Merge Locally
```bash
# Get main repo root for CWD safety
MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
cd "$MAIN_ROOT"

git checkout <base-branch>
git pull
git merge <feature-branch>

# Verify tests on merged result
pytest

# Only after merge succeeds: cleanup worktree (Step 6), then delete branch
git branch -d <feature-branch>
```

#### Option 2: Push and Create PR
```bash
git push -u origin <feature-branch>
```
Do NOT clean up the worktree — the user needs it alive to iterate on PR
feedback. Use `gh pr create` if the `gh` CLI is available.

#### Option 3: Keep As-Is
Report: "Keeping branch <name>. Worktree preserved at <path>."
Do not clean up the worktree.

#### Option 4: Discard
Confirm first:
```
This will permanently delete:
- Branch <name>
- All commits: <commit-list>
- Worktree at <path>

Type 'discard' to confirm.
```
Wait for exact confirmation. If confirmed:
```bash
MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
cd "$MAIN_ROOT"
# Cleanup worktree (Step 6), then force-delete branch:
git branch -D <feature-branch>
```

### Step 6: Cleanup Workspace

Only runs for Options 1 and 4. Options 2 and 3 always preserve the worktree.

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
WORKTREE_PATH=$(git rev-parse --show-toplevel)
```

- If `GIT_DIR == GIT_COMMON`: normal repo, no worktree to clean up. Done.
- If the worktree path is under `.worktrees/` or `worktrees/`: this
  workspace created it — we own cleanup:
  ```bash
  MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
  cd "$MAIN_ROOT"
  git worktree remove "$WORKTREE_PATH"
  git worktree prune
  ```
- Otherwise: the host environment owns this workspace. Do NOT remove it.
  If the platform provides a workspace-exit tool, use it. Otherwise, leave
  it in place.

## Quick Reference

| Option | Merge | Push | Keep Worktree | Cleanup Branch |
|---|---|---|---|---|
| 1. Merge locally | yes | - | - | yes |
| 2. Create PR | - | yes | yes | - |
| 3. Keep as-is | - | - | yes | - |
| 4. Discard | - | - | - | yes (force) |

## Common Mistakes

- **Skipping test verification**: merge broken code, create failing PR.
  Fix: always verify tests before offering options.
- **Open-ended questions**: "What should I do next?" is ambiguous. Fix:
  present exactly 4 structured options.
- **Cleaning up worktree for Option 2**: removes the worktree the user
  needs for PR iteration. Fix: only cleanup for Options 1 and 4.
- **Deleting branch before removing worktree**: `git branch -d` fails
  because the worktree still references the branch. Fix: merge first,
  remove worktree, then delete branch.
- **Running `git worktree remove` from inside the worktree**: command
  fails silently. Fix: always `cd` to the main repo root before
  `git worktree remove`.
- **Cleaning up harness-owned worktrees**: removing a worktree the harness
  created causes phantom state. Fix: only clean up worktrees under
  `.worktrees/` or `worktrees/`.
- **No confirmation for discard**: accidentally deletes work. Fix:
  require typed "discard" confirmation.

## Red Flags — Never

- Proceed with failing tests.
- Merge without verifying tests on the merged result.
- Delete work without typed confirmation.
- Force-push without explicit request (see `rules/08-git.md:33`).
- Remove a worktree before confirming merge success.
- Clean up worktrees you did not create (provenance check).
- Run `git worktree remove` from inside the worktree.

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Branch completion workflow | No prior equivalent — workflows ended with "Orchestrator summary" but no integration decision step |
| Branch model | Aligns with `rules/08-git.md:3-9` (feature/bugfix/hotfix branches, squash-merge to develop) |
| PR creation | Uses `gh pr create` if available; aligns with `rules/08-git.md:23` (push and open PR) |
| Test gate | Aligns with `rules/05-testing.md:6` (new code without tests is not mergeable) |
| Worktree cleanup | Pairs with `skills/using-git-worktrees/SKILL.md` (only clean up worktrees you created) |

This skill is advisory. It does not auto-merge or auto-discard without
user confirmation.

## Checklist
- [ ] Tests pass before presenting options
- [ ] Environment detected (normal repo vs worktree vs detached HEAD)
- [ ] Base branch determined (develop or main)
- [ ] Exactly 4 options presented (or 3 for detached HEAD)
- [ ] Option 1: merge verified with tests on merged result
- [ ] Option 2: worktree preserved for PR iteration
- [ ] Option 4: typed "discard" confirmation required
- [ ] Worktree cleanup only for Options 1 and 4
- [ ] `cd` to main repo root before `git worktree remove`
- [ ] `git worktree prune` run after removal
