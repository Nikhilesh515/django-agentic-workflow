# Skill: Django Signals

## When to Load
- Considering using signals (`post_save`, `pre_delete`, `m2m_changed`, etc.).
- Debugging unexpected side effects from signals.
- Deciding between signals, model methods, or service-layer code.
- Writing custom signals.

## Key Patterns

### When to Use Signals
- **Cross-app communication**: when app A needs to react to changes in app B without a direct dependency.
- **Decoupled side effects**: cache invalidation, search index updates, analytics events.
- **Framework hooks**: `post_migrate`, `user_logged_in` — places where Django expects signals.

### When NOT to Use Signals
- **Within the same app**: use model methods or service layer instead (explicit > implicit).
- **For business logic**: signals are hidden control flow; business rules belong in services.
- **For ordering-dependent operations**: signal execution order is undefined for multiple receivers.
- **For anything that needs to fail the parent operation**: `post_save` cannot prevent the save.
- **For test-fragile side effects**: signals fire in tests too; use `@override_settings(SIGNAL=None)` or disconnect in tests.

### Built-in Signals
```python
from django.db.models.signals import post_save, pre_delete, m2m_changed
from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in


@receiver(post_save, sender=Order)
def order_saved(sender, instance, created, **kwargs):
    if created:
        send_order_confirmation.delay(instance.id)


@receiver(pre_delete, sender=Document)
def document_deleted(sender, instance, **kwargs):
    instance.file.delete(save=False)


@receiver(user_logged_in)
def log_login(sender, request, user, **kwargs):
    logger.info("User %s logged in", user.id)
```

### Custom Signals
```python
from django.dispatch import Signal, receiver

order_shipped = Signal()


# Send
order_shipped.send(sender=Order, order=order, tracking_number="XYZ")

# Receive
@receiver(order_shipped)
def notify_customer(sender, order, tracking_number, **kwargs):
    send_shipping_email.delay(order.id, tracking_number)
```

### Connecting in apps.py (Not signals.py)
```python
# apps/order/apps.py
from django.apps import AppConfig


class OrderConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.order"

    def ready(self):
        from . import signals  # noqa: F401  -- imports register receivers
```
- Do NOT import signals in `__init__.py` or `models.py` — causes duplicate registration.
- The `ready()` hook ensures signals are connected after the app registry is ready.

### m2m_changed Signal
```python
from django.db.models.signals import m2m_changed


@receiver(m2m_changed, sender=User.groups.through)
def groups_changed(sender, instance, action, pk_set, **kwargs):
    if action == "post_add":
        logger.info("User %s added to groups %s", instance.id, pk_set)
```
- Actions: `pre_add`, `post_add`, `pre_remove`, `post_remove`, `pre_clear`, `post_clear`.
- `pk_set` is the set of PKs being added/removed (not available for `*_clear`).

## Signal Anti-Patterns

| Anti-Pattern | Problem | Fix |
|---|---|---|
| Heavy work in `post_save` | Blocks the request | Dispatch a Celery task instead |
| Raising in `post_save` | Cannot prevent the save; exception propagates | Validate in `pre_save` or in the serializer |
| Querying the DB in `post_save` for related objects | N+1 or stale data | Use `instance` directly; related objects may not be refreshed |
| Multiple receivers with order dependency | Undefined execution order | Refactor into a single receiver or a service |
| Signal receiver in `models.py` | Couples model to side-effect | Move to `signals.py`, import in `apps.py` `ready()` |
| Forgetting `**kwargs` in receiver | Crashes on unexpected kwargs | Always accept `**kwargs` |
| Not disconnecting in tests | Side effects leak across tests | Use `@override_settings` or disconnect/reconnect in setUp/tearDown |

## Testing Signals
```python
from django.test import TestCase
from django.db.models.signals import post_save
from apps.order.signals import order_saved


class TestOrderSignal(TestCase):
    def setUp(self):
        self.signal = post_save
        self.receivers = self.signal.receivers[:]

    def tearDown(self):
        self.signal.receivers = self.receivers

    def test_order_create_dispatches_confirmation(self):
        with self.assertLogs("apps.order", level="INFO") as cm:
            Order.objects.create(...)
        self.assertIn("confirmation", cm.output[0])
```
- Better: use `captureOnCommitCallbacks` (Django 4.0+) for `on_commit` callbacks.
- Best: test the receiver function directly by calling it, not by triggering the signal.

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Signal usage guidance | No prior rule; `rules/06-performance.md:12` mentions signals for cache invalidation but no skill |
| `apps.py` `ready()` pattern | Aligns with `rules/01-django-core.md:13` (apps.py) |
| Anti-patterns | No prior equivalent |

## Checklist
- [ ] Signal is the right tool (cross-app, decoupled side-effect) — not a substitute for a method call
- [ ] No business logic in the receiver
- [ ] No heavy/synchronous work — dispatched to Celery if needed
- [ ] Receiver imported in `apps.py` `ready()`, not in `models.py` or `__init__.py`
- [ ] Receiver accepts `**kwargs`
- [ ] No order dependency between multiple receivers
- [ ] Tests disconnect or isolate signals to prevent cross-test leakage
- [ ] `transaction.on_commit()` used if the receiver queries the DB (see `rules/12-database-transactions.md`)
