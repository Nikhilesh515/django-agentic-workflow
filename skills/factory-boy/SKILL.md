# Skill: factory_boy

## When to Load
- Writing test factories (required by `rules/05-testing.md:24`).
- Creating test data for API tests, unit tests, integration tests.
- Using `SubFactory`, `Sequence`, `LazyAttribute`, post-generation hooks.

## Key Patterns

### Basic Factory
```python
# apps/user/tests/factories.py
import factory
from apps.user.models import User


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    email = factory.Sequence(lambda n: f"user{n}@example.com")
    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    is_active = True
```
- `DjangoModelFactory` calls `Model.objects.create()` (uses the manager, not `__init__`).
- `Sequence` ensures uniqueness across factory calls.
- `Faker` generates realistic random data (names, emails, addresses, etc.).

### SubFactory (Related Objects)
```python
# apps/order/tests/factories.py
import factory
from apps.order.models import Order
from apps.user.tests.factories import UserFactory


class OrderFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Order

    user = factory.SubFactory(UserFactory)
    status = "pending"
    total = factory.Faker("pydecimal", left_digits=3, right_digits=2, positive=True)
```
- `SubFactory` creates the related object automatically if not provided.
- Passing `user=user` overrides the SubFactory (no new user created).

### LazyAttribute (Computed Fields)
```python
class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    email = factory.LazyAttribute(lambda obj: f"{obj.first_name}.{obj.last_name}@example.com".lower())
```
- `LazyAttribute` computes a value from other fields at creation time.
- The lambda receives the partially-constructed object.

### Post-Generation Hooks
```python
class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    email = factory.Sequence(lambda n: f"user{n}@example.com")

    @factory.post_generation
    def password(self, create, extracted, **kwargs):
        if not create:
            return
        raw_password = extracted or "TestPass123!"
        self.set_password(raw_password)
        self.save()
```
- `post_generation` runs after the factory creates the object.
- `extracted` is the value passed to the factory: `UserFactory(password="custom")`.
- `create=False` when using `build()` — skip DB-related setup in that case.
- Use for fields that need special handling (passwords, file uploads, M2M).

### RelatedFactory (Reverse Relations)
```python
class OrderWithItemsFactory(OrderFactory):
    @factory.post_generation
    def items(self, create, extracted, **kwargs):
        if not create:
            return
        if extracted:
            for item_data in extracted:
                OrderItemFactory(order=self, **item_data)
        else:
            OrderItemFactory.create_batch(3, order=self)
```
- Usage: `OrderWithItemsFactory()` creates an order with 3 items.
- Usage: `OrderWithItemsFactory(items=[{"quantity": 2}])` creates with custom items.

### Factory Traits
```python
class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    email = factory.Sequence(lambda n: f"user{n}@example.com")
    is_active = True

    class Params:
        admin = factory.Trait(is_staff=True, is_superuser=True)
        inactive = factory.Trait(is_active=False)
```
- Usage: `UserFactory(admin=True)` creates a staff superuser.
- Usage: `UserFactory(inactive=True)` creates an inactive user.
- Traits are composable: `UserFactory(admin=True, inactive=True)`.

### Build vs Create
```python
user = UserFactory()                 # create() -> saved to DB
user = UserFactory.build()           # build() -> in-memory, NOT saved
users = UserFactory.create_batch(5)  # 5 saved users
users = UserFactory.build_batch(5)   # 5 in-memory users
```
- Use `build()` when you need an object for serializer validation but not for DB queries.
- Use `create()` for API tests, DB-level tests, integration tests.

### Faker Integration
```python
class OrderFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Order

    total = factory.Faker("pydecimal", left_digits=3, right_digits=2, positive=True)
    notes = factory.Faker("sentence", nb_words=10)
    created_at = factory.Faker("date_time_this_year", tzinfo=timezone.utc)
```
- Faker providers: `first_name`, `last_name`, `email`, `sentence`, `pyint`, `pydecimal`, `date_time`, `uuid4`, `url`, `text`.
- See Faker docs for the full provider list.

### Seeding (Determinism)
```python
import factory

factory.Faker.add_provider(...)  # custom provider
# Seed for deterministic tests (see rules/05-testing.md:33)
Faker.seed(42)  # or via conftest.py
```
- Seed Faker in `conftest.py` to ensure deterministic test data (see `rules/05-testing.md:33`).

## Factory Organization
- One factory file per app: `apps/<app>/tests/factories.py`.
- One factory class per model: `UserFactory`, `OrderFactory`, `OrderItemFactory`.
- Import cross-app factories by string path to avoid circular imports: `factory.SubFactory("apps.user.tests.factories.UserFactory")`.
- Register factories in `conftest.py` as fixtures for convenient access.

## Common Pitfalls

| Pitfall | Fix |
|---|---|
| Unique constraint violations across tests | Use `Sequence` for unique fields, not hardcoded values |
| Tests depend on factory-created related data | Use `build()` or pass explicit relations to control what's created |
| `set_password` not called | Use `post_generation` hook for password fields |
| Circular imports between app factories | Use string path in `SubFactory` |
| Random test failures from Faker | Seed Faker in `conftest.py` (see `rules/05-testing.md:33`) |
| Factory creates too many objects (slow tests) | Use `build()` where possible; `create_batch` with small numbers |
| Factory doesn't trigger signals | `DjangoModelFactory` uses `Model.objects.create()` which does trigger signals |
| M2M fields not set | Use `post_generation` hook for M2M (M2M requires the instance to be saved first) |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Factory patterns | `rules/05-testing.md:24` mandates factory_boy; this gives the patterns |
| Determinism | Aligns with `rules/05-testing.md:31-35` (no random data without seeded RNG) |
| Naming | `UserFactory` per `rules/07-naming.md:34` |

## Checklist
- [ ] One factory class per model, named `<Model>Factory`
- [ ] `Sequence` for unique fields (email, username)
- [ ] `SubFactory` for FK relations (string path for cross-app)
- [ ] `LazyAttribute` for computed fields
- [ ] `post_generation` for special fields (passwords, M2M, files)
- [ ] `Traits` for variants (admin, inactive, etc.)
- [ ] Faker seeded in `conftest.py` for determinism
- [ ] `build()` used where DB not needed
- [ ] No hardcoded unique values (use `Sequence` or `Faker`)
- [ ] Factories in `apps/<app>/tests/factories.py`
