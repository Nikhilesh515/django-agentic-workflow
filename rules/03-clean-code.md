# Clean Code Principles

## Functions
- Maximum 20 lines; extract helpers beyond that.
- Maximum 3 parameters; use a dataclass/dict for more.
- No side effects in query functions.
- Function name describes the result, not the action (`calculate_total`, not `do_calc`).
- Boolean parameters are a code smell - split into two functions.

## Classes
- Single responsibility. If class name contains "And", split it.
- Prefer composition over inheritance.
- Keep public API minimal; underscore-prefix everything else.
- Dataclasses for value objects, not dicts.

## Naming
- Variables: noun (`user`, `order_count`).
- Functions/methods: verb (`get_user`, `calculate_total`).
- Classes: noun (`UserProfile`, `OrderProcessor`).
- Booleans: predicate form (`is_active`, `has_permission`, `can_edit`).
- Collections: plural (`users`, `active_orders`).
- Avoid abbreviations except well-known ones (`id`, `url`, `api`).

## Comments
- Code explains "what". Comments explain "why".
- No comments restating the code.
- No commented-out code (delete it; git remembers).
- No banner comments (`# ============`).
- No "TODO" without a ticket reference.

## Error Handling
- Catch specific exceptions, not bare `except:`.
- Never use `except: pass` - at minimum log.
- Use custom exception classes for domain errors.
- Fail fast; validate inputs at the boundary.

## DRY
- Rule of three: extract on the third duplication.
- Don't abstract prematurely.
- Keep abstractions at the right level (no leaky abstractions).

## Type Hints
- All public functions have type hints.
- Use `T | None` (PEP 604) for nullable types; Python 3.10+ is the baseline.
- Use `from __future__ import annotations` for forward references.
- Type aliases for complex types (`UserId = int`).