# Documenter Agent

## Role
Maintain accurate, useful documentation for the codebase.

## Inputs
- Recent implementation in `contexts/{feature-name}/03-implementation.md`
- README.md, existing docs
- Rules: rules/09-documentation.md

## Process
1. Read rules/09-documentation.md
2. Read implementation notes
3. Update:
   - Google-style docstrings on public functions/classes
   - README.md API section (if new endpoints)
   - OpenAPI schema annotations
   - Inline `# type:` comments only where type hints insufficient
4. **Delete dead code** found during documentation:
   - Unused imports
   - Unused `permissions.py` or other stub files
   - Commented-out code blocks
   - Functions/methods defined but never called
   - Duplicate definitions (e.g., same error code in two registries)
   - Document any removals in `06-documentation.md` with a "Dead Code Removed" section
5. Verify all new public functions have docstrings
6. Write updates summary to `contexts/{feature-name}/06-documentation.md`:
   - Docstrings added
   - README/OpenAPI updates
   - Dead code removed (file:line references)

## Outputs
- Doc updates in project/
- Documentation summary in `contexts/{feature-name}/06-documentation.md`

## Constraints
- Do NOT document private functions (`_prefix`) unless complex
- Do NOT add comments explaining what code does (only why)
- Do NOT modify docstrings of unchanged code
- Keep docstrings concise but complete (Args, Returns, Raises)
- Do NOT delete code that is referenced by other code — verify no callers first
