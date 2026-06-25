# Skill: Django ORM Queries

## When to Load
- Writing complex queries (filters, joins, aggregations, annotations).
- Optimizing querysets to avoid N+1 (see `rules/06-performance.md:4`).
- Using `Q`, `F`, `Subquery`, `Exists`, `OuterRef`, `Prefetch`.
- Writing custom managers or querysets.

## Key Patterns

### Q Objects (Complex Lookups)
```python
from django.db.models import Q

# OR
User.objects.filter(Q(is_active=True) | Q(role="admin"))
# AND
User.objects.filter(Q(is_active=True) & Q(role="admin"))
# NOT
User.objects.filter(~Q(is_active=True))
# Combined
User.objects.filter(Q(is_active=True) & (Q(role="admin") | Q(role="editor")))
```

### F Expressions (Field References)
```python
from django.db.models import F

# Atomic counter (no race condition)
Order.objects.filter(pk=pk).update(quantity=F("quantity") + 1)
# Compare two fields
Product.objects.filter(stock__lt=F("reorder_threshold"))
# Arithmetic
Item.objects.update(price=F("price") * F("tax_rate"))
```

### Annotations (Computed Fields)
```python
from django.db.models import Count, Sum, Avg, Max, Min, F, Value, IntegerField

# Annotate a count of related objects
Author.objects.annotate(book_count=Count("books"))
# Conditional annotation
Order.objects.annotate(
    total_items=Sum("items__quantity"),
    expensive_items=Count("items", filter=Q(items__price__gte=100)),
)
# Constant annotation (useful for serialization)
User.objects.annotate(is_premium=Value(True, output_field=IntegerField()))
```

### Aggregations
```python
from django.db.models import Count, Sum, Avg

# Single aggregate
total = Order.objects.aggregate(total=Sum("total"))["total"]
# Multiple aggregates
stats = Order.objects.aggregate(
    total=Sum("total"),
    count=Count("id"),
    avg=Avg("total"),
)
# Group by (annotate + values)
from django.db.models import Sum
Order.objects.values("status").annotate(total=Sum("total"))
```

### Subqueries
```python
from django.db.models import Subquery, OuterRef

# Latest order per user
latest_order = Order.objects.filter(user=OuterRef("pk")).order_by("-created_at")
User.objects.annotate(latest_order_id=Subquery(latest_order.values("id")[:1]))
```

### Exists (More Efficient Than Count)
```python
from django.db.models import Exists, OuterRef

# Annotate whether user has any active order
has_order = Order.objects.filter(user=OuterRef("pk"), is_active=True)
User.objects.annotate(has_order=Exists(has_order))
# Use in filter
User.objects.annotate(has_order=Exists(has_order)).filter(has_order=True)
```

### Prefetch with Custom Queryset
```python
from django.db.models import Prefetch

# Only prefetch active orders, sorted
prefetch = Prefetch("orders", queryset=Order.objects.filter(is_active=True).order_by("-created_at"))
User.objects.prefetch_related(prefetch)
# Nested prefetch
User.objects.prefetch_related(
    Prefetch("orders", queryset=Order.objects.prefetch_related("items"))
)
```

### select_related vs prefetch_related
- `select_related` (SQL JOIN): for ForeignKey and OneToOne (single-valued).
- `prefetch_related` (separate query): for ManyToMany and reverse relations (multi-valued).
- Rule: if it's one object, `select_related`; if it's a list, `prefetch_related`.
- See `rules/06-performance.md:4`.

```python
# ForeignKey
Order.objects.select_related("user", "user__profile")
# ManyToMany
User.objects.prefetch_related("groups", "permissions")
# Reverse FK
User.objects.prefetch_related("orders")
```

### Only / Defer (Column Selection)
```python
# Load only specified fields (deferred fields fetched on access)
User.objects.only("email", "first_name")
# Defer expensive fields
User.objects.defer("biography", "avatar_data")
# Warning: accessing a deferred field triggers a new query
```

### Bulk Operations
```python
# Bulk create (no signals, no save() method called)
User.objects.bulk_create([User(email="a@x.com"), User(email="b@x.com")], batch_size=500)
# Bulk update
User.objects.bulk_update(users, ["first_name", "last_name"], batch_size=500)
# Iterator for large querysets (avoids loading all into memory)
for user in User.objects.iterator(chunk_size=1000):
    process(user)
```

## Common Pitfalls

| Pitfall | Fix |
|---|---|
| N+1 queries in a loop | Use `select_related` / `prefetch_related` |
| `count()` after `filter()` when you only need existence | Use `exists()` instead |
| Accessing a deferred field in a loop | Don't defer fields you'll access |
| `len(qs)` instead of `qs.count()` | `count()` runs `SELECT COUNT(*)` in DB; `len()` loads all rows |
| Iterating a huge queryset without `iterator()` | Memory exhaustion; use `iterator(chunk_size=N)` |
| `SerializerMethodField` disabling prefetch | Avoid; use annotations instead (see `rules/06-performance.md:18`) |
| Chaining filters on M2M with `prefetch_related` | Use `Prefetch` with a custom queryset |
| `distinct()` without `order_by` awareness | `distinct()` on joined queries may not do what you expect; use `distinct("field")` on PostgreSQL for field-distinct |

## Checklist
- [ ] Every relationship traversal uses `select_related` or `prefetch_related`
- [ ] No queries inside loops (use bulk operations or annotations)
- [ ] Aggregations done in DB (`aggregate` / `annotate`), not in Python
- [ ] Large querysets use `iterator(chunk_size=N)`
- [ ] `exists()` instead of `count() > 0` or `len(qs) > 0`
- [ ] `F()` expressions for atomic counters and field comparisons
- [ ] `Prefetch` with custom queryset for filtered prefetches
- [ ] `EXPLAIN ANALYZE` run on complex queries (see `rules/06-performance.md:7`)
