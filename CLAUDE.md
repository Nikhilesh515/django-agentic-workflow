# CLAUDE.md

This workspace uses an agentic workflow system. Read `AGENTS.md` first for the full registry.

## Claude Code Specifics
- Slash commands are in `.claude/commands/`
- Each command file delegates to the corresponding `agents/*.md`
- The orchestrator slash command is `/full-cycle`
- Use `contexts/` for inter-agent handoff
- All rules in `rules/` apply equally to Claude

## Quick Start
- `/plan <task>` — get an implementation plan
- `/full-cycle <task>` — run plan -> review -> implement -> test -> review
- `/review` — review current changes