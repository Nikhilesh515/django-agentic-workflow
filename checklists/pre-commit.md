# Pre-Commit Checklist

Run this before committing.

- [ ] `git diff` reviewed line-by-line
- [ ] No debug code (`print`, `pdb`, commented-out blocks)
- [ ] No secrets or `.env` content
- [ ] Commit message follows Conventional Commits
- [ ] Single logical change per commit
- [ ] Pre-commit hooks pass (`pre-commit run --all-files`)