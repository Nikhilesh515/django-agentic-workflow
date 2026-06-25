# Naming Conventions

## Files
- Python: `snake_case.py`.
- One class per file when class is significant.
- Test files: `test_<module>.py`.
- Templates: `app/model_action.html`.

## Python
- Modules: `snake_case`.
- Classes: `PascalCase`.
- Functions/methods: `snake_case`.
- Variables: `snake_case`.
- Constants: `UPPER_SNAKE_CASE`.
- Private: `_leading_underscore`.
- Type variables: `PascalCase` (`T`, `UserT`).

## Django
- Models: singular noun (`User`, not `Users`).
- Model fields: `snake_case` (`created_at`).
- Related names: plural (`user.orders`).
- URL patterns: `kebab-case` (`/api/v1/user-profiles/`).
- URL names: `app:resource-action` (`user:profile-detail`).

## DRF
- ViewSets: `<Model>ViewSet` or `<Resource>ViewSet`.
- Serializers: `<Model>Serializer`, `<Model>DetailSerializer`, `<Model>WriteSerializer`.
- Permissions: `<Action><Resource>Permission` (`CanEditUserPermission`).
- Throttles: `<Scope>RateThrottle` (`LoginRateThrottle`).

## Tests
- Classes: `Test<Subject>`.
- Methods: `test_<scenario>_<expected>`.
- Factories: `<Model>Factory` (`UserFactory`).

## Git
- Branches: `<type>/<ticket>-<short-desc>` (`feature/JIRA-123-user-profile`).
- Commits: `<type>(<scope>): <subject>` - Conventional Commits.
- PR titles: same as commit format.