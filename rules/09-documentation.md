# Documentation Rules

## Docstrings (Google Style)
```python
def function_name(arg1: int, arg2: str) -> bool:
    """Short one-line summary.

    Longer description if needed, explaining behavior,
    edge cases, and important caveats.

    Args:
        arg1: Description of arg1.
        arg2: Description of arg2.

    Returns:
        Description of return value.

    Raises:
        ValueError: When arg1 is negative.
    """
```

## When to Document
- All public classes, methods, functions.
- All custom DRF permission classes (purpose, when it grants).
- All custom exception classes (when raised, what it means).
- All management commands (what they do, expected usage).
- Complex algorithms (the "why", not the "what").

## When NOT to Document
- Private functions (`_prefix`) unless complex.
- Trivial getters/setters.
- Obvious code (`self.name = name`).
- Test methods (the test name is the doc).

## README Structure
- Project name + one-line description
- Badges (CI, coverage, version)
- Quickstart
- Configuration
- Development setup
- Testing
- Deployment
- Contributing
- License

## API Documentation
- Generated via drf-spectacular.
- Maintain `@extend_schema` decorators on all views.
- Document all error responses.
- Tag endpoints by app.
- Include example request/response payloads.