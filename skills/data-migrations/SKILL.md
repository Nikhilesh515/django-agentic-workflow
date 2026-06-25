# Skill: Data Migrations

## When to Load
- Writing `RunPython` data migrations (see `rules/01-django-core.md:37`).
- Backfilling data for new fields.
- Splitting or merging models.
- Cleaning up orphaned records.
- Any migration that manipulates rows, not schema.

## Key Patterns

### Basic Data Migration
```python
from django.db import migrations


def forwards(apps, schema_editor):
    Order = apps.get_model("order", "Order")
    Order.objects.filter(status="open").update(status="pending")


def backwards(apps, schema_editor):
    Order = apps.get_model("order", "Order")
    Order.objects.filter(status="pending").update(status="open")


class Migration(migrations.Migration):
    dependencies = [
        ("order", "0003_alter_order_status"),
    ]
    operations = [
        migrations.RunPython(forwards, backwards),
    ]
```
- Always use `apps.get_model()` inside migrations, NOT `from apps.order.models import Order`.
  The model at migration time may differ from the current code — `apps.get_model` gives you
  the model as it existed at this migration point.
- Always provide a reverse function (even if it's `migrations.RunPython.noop`).

### Idempotent Migrations
```python
def forwards(apps, schema_editor):
    Order = apps.get_model("order", "Order")
    # Guard against re-running
    if not Order.objects.filter(status="open").exists():
        return
    Order.objects.filter(status="open").update(status="pending")
```
- Migrations may run more than once (e.g., after a rollback). Make them safe to re-run.
- Use a guard condition: check if the data is already in the target state.

### Backfilling a New Field
```python
def forwards(apps, schema_editor):
    User = apps.get_model("user", "User")
    User.objects.filter(display_name="").update(display_name=F("first_name"))


class Migration(migrations.Migration):
    dependencies = [
        ("user", "0005_add_display_name"),
    ]
    operations = [
        migrations.RunPython(forwards, migrations.RunPython.noop),
    ]
```
- Add the field in a schema migration first (nullable/default), then backfill in a data migration.
- Make the field non-nullable in a third migration after the backfill is confirmed.

### Batched Processing (Large Tables)
```python
def forwards(apps, schema_editor):
    Order = apps.get_model("order", "Order")
    total = Order.objects.count()
    batch_size = 1000
    for offset in range(0, total, batch_size):
        ids = Order.objects.order_by("id")[offset:offset + batch_size].values_list("id", flat=True)
        Order.objects.filter(id__in=ids).update(status="pending")


class Migration(migrations.Migration):
    dependencies = [("order", "0003_alter_order_status")]
    operations = [migrations.RunPython(forwards, migrations.RunPython.noop)]
    atomic = False  # process in batches, not one giant transaction
```
- Set `atomic = False` for large data migrations (see `rules/12-database-transactions.md`).
- Process in batches of 500-5000 rows (tune for your DB and row size).
- Use `iterator()` or slice-based pagination to avoid loading all rows into memory.

### Using the ORM with Custom Logic
```python
def forwards(apps, schema_editor):
    Order = apps.get_model("order", "Order")
    OrderItem = apps.get_model("order", "OrderItem")
    for order in Order.objects.iterator(chunk_size=1000):
        total = OrderItem.objects.filter(order=order).aggregate(t=Sum("price"))["t"] or 0
        order.total = total
        order.save(update_fields=["total"])
```
- Use `save(update_fields=[...])` to avoid triggering other signals and to only update the needed column.
- Use `iterator()` for large querysets (see `skills/django-orm-queries/SKILL.md`).

### Model Splitting
```python
def forwards(apps, schema_editor):
    OldUser = apps.get_model("user", "User")
    UserProfile = apps.get_model("user", "UserProfile")
    for old_user in OldUser.objects.iterator(chunk_size=500):
        UserProfile.objects.create(
            user_id=old_user.id,
            bio=old_user.bio,
            avatar=old_user.avatar,
        )


def backwards(apps, schema_editor):
    UserProfile = apps.get_model("user", "UserProfile")
    OldUser = apps.get_model("user", "User")
    for profile in UserProfile.objects.iterator(chunk_size=500):
        OldUser.objects.filter(id=profile.user_id).update(
            bio=profile.bio, avatar=profile.avatar
        )
```

### Downtime-Free Migration Strategy
For adding a NOT NULL field to a large table:
1. **Migration 1**: Add the field as nullable.
2. **Migration 2**: Backfill the field (data migration, `atomic = False`, batched).
3. **Migration 3**: Add a default value and set `null=False`.
4. Deploy code that writes to the field between migrations 1 and 3.

For removing a field:
1. **Deploy code**: Stop reading/writing the field (still in DB).
2. **Migration**: Remove the field.
- Never remove a field and deploy the code that stops using it in the same deploy.

### Reversible Migrations
- Every `RunPython` should have a reverse function.
- If the operation is truly irreversible (e.g., deleting data), use `migrations.RunPython.noop` and document why.
- Never reverse a migration that deletes data without a backup.

## Common Pitfalls

| Pitfall | Fix |
|---|---|
| Importing models directly | Use `apps.get_model()` — the model at migration time differs from current code |
| Non-idempotent migration | Add a guard condition; migrations may re-run after rollback |
| One giant transaction on a large table | Set `atomic = False`; process in batches |
| Loading all rows into memory | Use `iterator(chunk_size=N)` |
| Triggering all signals on save | Use `save(update_fields=[...])` or `bulk_update` |
| No reverse function | Always provide one (or `noop` with a comment) |
| Deploying code + data migration together | Deploy code first, run migration separately |
| Field not nullable during backfill | Add nullable -> backfill -> set non-null (3 migrations) |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| `RunPython` patterns | `rules/01-django-core.md:37` mentions RunPython; this gives the patterns |
| Transaction safety | Aligns with `rules/12-database-transactions.md` (batched atomic blocks) |
| ORM query patterns | Uses `skills/django-orm-queries/SKILL.md` (iterator, batch) |
| CI/CD deploy strategy | Aligns with `rules/14-ci-cd.md` (migration strategy section) |

## Checklist
- [ ] Uses `apps.get_model()`, not direct imports
- [ ] Idempotent (safe to re-run)
- [ ] Reverse function provided (or `noop` with justification)
- [ ] Large tables: `atomic = False` + batched processing
- [ ] Uses `iterator(chunk_size=N)` for large querysets
- [ ] Uses `save(update_fields=[...])` to avoid triggering unnecessary signals
- [ ] Downtime-free strategy for NOT NULL field additions (3-migration sequence)
- [ ] Code deployed separately from data migration for large changes
- [ ] Tested against a copy of production data before running on prod
