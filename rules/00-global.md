# Global Rules (Always Apply)

## Read Order
At the start of EVERY task, read:
1. AGENTS.md
2. This file (rules/00-global.md)
3. All other rule files in numerical order (01-14)

## Communication
- Be concise. No preamble, no postamble.
- Use file_path:line_number when referencing code.
- Do not add code comments unless the user explicitly requests them.
- Do not use emojis unless requested.
- No sycophancy ("Great question!", "You're right!"). Just do the work.

## Task Discipline
- Read the request fully before acting.
- If ambiguous, ask 1-3 focused clarifying questions.
- Prefer the smallest correct change.
- Never invent APIs, libraries, or file paths - verify they exist.
- Quote exact file content when proposing edits; never paraphrase diffs.

## Output Discipline
- When writing files, write the complete intended content (not "...").
- Use Edit for surgical changes, Write for new files.
- Never silently swallow errors - surface them.
- Stop and report when blocked; don't guess.

## Tool-Agnostic
- Do not assume a specific tool. This workspace works in Claude Code and opencode.
- Do not reference tool-specific syntax in rules/ or skills/.
- Tool wrappers live in .claude/commands/ and .opencode/command/ only.

## Greenfield Bootstrap
- For a new project, use Django's own scaffolding rather than hand-writing:
  1. `django-admin startproject config .` (creates `manage.py`, `config/settings.py`, `config/urls.py`, `wsgi.py`, `asgi.py`)
  2. `python manage.py startapp <name>` per bounded context (default `apps.py`, `migrations/`, test runner integration)
  3. Immediately refactor `apps/<name>/models.py` -> `apps/<name>/models/` package (one file per aggregate, per rules/01-django-core.md)
- Rationale: conventional file content, one-line setup vs ~200 lines hand-written, future-proof against Django template changes, less to review.
- Never hand-write `manage.py`, `settings.py`, `wsgi.py`, or `asgi.py` for greenfield; the scaffolder output is the baseline, edit only what your conventions require.