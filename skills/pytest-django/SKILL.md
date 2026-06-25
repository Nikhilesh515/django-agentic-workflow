# Skill: pytest-django

## When to Load
- Setting up pytest as the test runner (alternative to Django's `manage.py test`).
- Writing tests with `@pytest.mark.django_db`.
- Using fixtures, `conftest.py`, parametrize.
- Configuring pytest-django settings.

## Key Patterns

### Configuration
```ini
# pytest.ini or pyproject.toml [tool.pytest.ini_options]
DJANGO_SETTINGS_MODULE = project.config.settings.test
python_files = ["test_*.py"]
addopts = "--reuse-db --cov=project/apps --cov-report=term-missing"
```
- `--reuse-db` speeds up runs by reusing the test DB between runs (use `--create-db` to force recreate).
- Set `DJANGO_SETTINGS_MODULE` to the test settings module (see `rules/01-django-core.md:8`).

### Basic Test
```python
import pytest
from apps.order.models import Order


@pytest.mark.django_db
def test_order_creation():
    order = Order.objects.create(status="pending")
    assert order.status == "pending"
    assert order.id is not None
```
- `@pytest.mark.django_db` wraps the test in a transaction (like Django's `TestCase`).
- Use `@pytest.mark.django_db(transaction=True)` for `TransactionTestCase` behavior (needed for `on_commit` testing).

### Fixtures
```python
# apps/order/tests/conftest.py
import pytest
from apps.order.models import Order
from apps.user.models import User


@pytest.fixture
def user(db):
    return User.objects.create(email="test@example.com")


@pytest.fixture
def order(db, user):
    return Order.objects.create(user=user, status="pending")
```
- Fixtures are functions that provide test data; dependencies are injected by argument name.
- `db` fixture enables DB access (required for any fixture that touches the DB).
- Fixture scope: `function` (default), `class`, `module`, `session`.
- Use `session` scope for expensive fixtures (e.g., a base user) combined with `django_db_setup`.

### conftest.py
```python
# project/tests/conftest.py  -- project-wide fixtures
import pytest
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def authed_client(api_client, user):
    api_client.force_authenticate(user=user)
    return api_client
```
- `conftest.py` fixtures are available to all tests in the same directory and subdirectories.
- Do NOT import from `conftest.py` — pytest discovers it automatically.
- Place project-wide fixtures in `project/tests/conftest.py`; app-specific in `apps/<app>/tests/conftest.py`.

### Parametrize
```python
@pytest.mark.parametrize("status,expected_code", [
    ("pending", 200),
    ("shipped", 200),
    ("cancelled", 200),
    ("invalid", 400),
])
@pytest.mark.django_db
def test_order_status_filter(authed_client, status, expected_code):
    response = authed_client.get(f"/api/v1/orders/?status={status}")
    assert response.status_code == expected_code
```
- Each parametrize entry runs as a separate test.
- Use for testing multiple inputs/outputs without duplicating test code.
- Test IDs: `test_order_status_filter[pending-200]`, etc.

### API Tests
```python
import pytest
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_list_orders(authed_client, order):
    response = authed_client.get("/api/v1/orders/")
    assert response.status_code == 200
    assert response.data["count"] == 1


@pytest.mark.django_db
def test_create_order(authed_client, user):
    response = authed_client.post("/api/v1/orders/", {"user": user.id, "status": "pending"})
    assert response.status_code == 201
```
- Use `APIClient` per `rules/05-testing.md:22`.
- Use `force_authenticate` via a fixture per `rules/05-testing.md:23`.

### Testing on_commit
```python
from django.test import captureOnCommitCallbacks


@pytest.mark.django_db(transaction=True)
def test_order_create_sends_email(order_factory):
    with captureOnCommitCallbacks(execute=True) as callbacks:
        order = order_factory()
    assert len(callbacks) == 1
```
- Requires `transaction=True` on `django_db` mark.
- `execute=True` runs the callbacks immediately instead of waiting for the real commit.

### Marks
```python
# pytest.ini
markers = [
    "slow: marks tests as slow (deselect with '-m \"not slow\"')",
    "integration: marks as integration test",
]

# Usage
@pytest.mark.slow
@pytest.mark.django_db
def test_bulk_import():
    ...
```
- Run fast tests only: `pytest -m "not slow"`.
- Run integration tests: `pytest -m "integration"`.

### Factory Integration
```python
# apps/order/tests/factories.py
import factory
from apps.order.models import Order


class OrderFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Order

    user = factory.SubFactory("apps.user.tests.factories.UserFactory")
    status = "pending"
    total = factory.Faker("pydecimal", left_digits=3, right_digits=2, positive=True)


# In tests
@pytest.fixture
def order(db):
    return OrderFactory()
```
- See `skills/factory-boy/SKILL.md` for factory patterns.
- Import factories in `conftest.py` or directly in test files.

## pytest vs Django TestCase

| Feature | pytest-django | Django TestCase |
|---|---|---|
| Fixtures | Function-based, composable | Class-based `setUp`/`tearDown` |
| DB isolation | `@pytest.mark.django_db` | Automatic (transaction rollback) |
| Parametrize | `@pytest.mark.parametrize` | Manual loops or subTest |
| Assertion messages | Rich assert introspection | `self.assertEqual` etc. |
| Test discovery | `test_*.py` auto-discovered | `manage.py test` |
| Recommendation | New projects, more flexible | Legacy projects, simpler setup |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| pytest runner setup | `rules/05-testing.md:27` mentions pytest-django; this gives the patterns |
| Fixture patterns | No prior guidance; complements `rules/05-testing.md:29` (factories, not raw SQL) |
| `conftest.py` layout | No prior guidance |
| `captureOnCommitCallbacks` | Aligns with `rules/12-database-transactions.md` (on_commit testing) |

## Checklist
- [ ] `DJANGO_SETTINGS_MODULE` set to test settings in pytest config
- [ ] `@pytest.mark.django_db` on every test that touches the DB
- [ ] Fixtures in `conftest.py` (project-wide or app-specific)
- [ ] No imports from `conftest.py` (auto-discovered)
- [ ] `APIClient` via a fixture for API tests
- [ ] `force_authenticate` via an `authed_client` fixture
- [ ] Parametrize used for multi-input tests
- [ ] `captureOnCommitCallbacks` used for `on_commit` testing
- [ ] Custom marks registered in `pytest.ini`
- [ ] Factory integration via `factory_boy` (see `skills/factory-boy/SKILL.md`)
