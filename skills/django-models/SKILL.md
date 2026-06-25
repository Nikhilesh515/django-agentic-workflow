# Skill: Django Models

## When to Load
- Creating or modifying Django models
- Designing database schema
- Writing migrations
- Working with model managers or querysets

## Key Patterns

### Base Model
```python
from django.db import models


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
```

### UUID Primary Key
```python
import uuid
from django.db import models


class Order(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # ...
```

### Custom Manager
```python
class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)


class SoftDeleteModel(models.Model):
    is_active = models.BooleanField(default=True)
    objects = models.Manager()
    active = ActiveManager()

    class Meta:
        abstract = True
```

### Indexes and Constraints
```python
class Meta:
    indexes = [
        models.Index(fields=["user", "-created_at"]),
    ]
    constraints = [
        models.UniqueConstraint(fields=["user", "email"], name="unique_user_email"),
    ]
```

## Checklist
- [ ] Abstract base for timestamps
- [ ] UUID or BigAutoField PK decided
- [ ] `__str__` defined
- [ ] `Meta.verbose_name` set
- [ ] Indexes for queried fields
- [ ] Soft delete pattern if needed
- [ ] Migration generated and reviewed