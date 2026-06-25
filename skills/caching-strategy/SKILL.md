# Skill: Caching Strategy

## When to Load
- Implementing caching for expensive computations or queries.
- Designing cache key schemes and invalidation patterns.
- Using `django-redis` or Django's cache framework.
- Debugging stale cache issues or cache stampedes.

## Key Patterns

### Cache Framework Setup
```python
# settings.py
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://localhost:6379/1",
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        },
        "KEY_PREFIX": "myproject",
        "TIMEOUT": 300,  # default 5 min
    }
}
```
- Use `django-redis` for production (mandated by `rules/06-performance.md:14`).
- Use `LocMemCache` for tests, `LocalMemCache` for dev.
- Set `KEY_PREFIX` per environment to prevent cross-environment cache collisions.

### Basic Caching
```python
from django.core.cache import cache


# Set
cache.set("key", value, timeout=300)  # 5 min
# Get
value = cache.get("key")  # None if missing
# Get with default
value = cache.get_or_set("key", compute_value, timeout=300)
# Delete
cache.delete("key")
# Many
cache.set_many({"k1": v1, "k2": v2}, timeout=300)
cache.get_many(["k1", "k2"])  # {"k1": v1, "k2": v2}
```

### Cache Key Design
- Keys must be: unique, deterministic, and human-debuggable.
- Pattern: `<prefix>:<app>:<model>:<id>:<variant>`
  - `myproject:order:order:uuid-123:detail`
  - `myproject:user:user:uuid-456:profile`
- Include all variables that affect the cached value in the key.
- Never use non-deterministic values (timestamps, random) in the key.
- Version keys when the cached shape changes: `myproject:order:order:uuid-123:detail:v2`.

```python
def order_cache_key(order_id, variant="detail"):
    return f"order:order:{order_id}:{variant}"


cache.set(order_cache_key(order.id), order_data, timeout=300)
```

### Cache-Aside (Most Common Pattern)
```python
def get_order(order_id):
    key = f"order:order:{order_id}:detail"
    data = cache.get(key)
    if data is None:
        data = serialize_order(Order.objects.get(pk=order_id))
        cache.set(key, data, timeout=300)
    return data
```
- Read from cache; on miss, read from DB and populate cache.
- On write: update DB, then invalidate cache (delete, not set — avoid stale data).

### Invalidation
```python
# On model save, invalidate the cache
from django.db.models.signals import post_save
from django.core.cache import cache


@receiver(post_save, sender=Order)
def invalidate_order_cache(sender, instance, **kwargs):
    cache.delete(f"order:order:{instance.id}:detail")
```
- **Delete, don't update**: delete the key on write; the next read repopulates it. This avoids race conditions where the cache is set with stale data.
- Invalidate all variants of a key: `cache.delete_many([f"order:order:{id}:detail", f"order:order:{id}:summary"])`.
- See `rules/06-performance.md:12` — use signals for cache invalidation, sparingly.

### Cache Stampede Prevention
```python
import time
from django.core.cache import cache


def get_order_with_lock(order_id):
    key = f"order:order:{order_id}:detail"
    lock_key = f"order:order:{order_id}:detail:lock"

    data = cache.get(key)
    if data is not None:
        return data

    # Only one process computes; others wait
    if cache.add(lock_key, "1", timeout=10):  # atomic set-if-not-exists
        try:
            data = serialize_order(Order.objects.get(pk=order_id))
            cache.set(key, data, timeout=300)
            return data
        finally:
            cache.delete(lock_key)
    else:
        # Wait and retry
        time.sleep(0.1)
        return get_order_with_lock(order_id)
```
- Stampede: many requests miss the cache simultaneously and all compute the same value.
- Use a lock (`cache.add` is atomic) so only one process computes; others wait and re-read.
- For high-traffic endpoints: use "stale-while-revalidate" (return stale data, trigger background refresh).

### Template Caching
```python
from django.views.decorators.cache import cache_page


@cache_page(60 * 5)  # 5 min
def order_list_view(request):
    ...
```
- `cache_page` caches the entire response by URL.
- Use for rarely-changing, public, non-personalized pages.
- Never use for authenticated endpoints (caches per-URL, not per-user).

### Low-Level Cache API
```python
from django.core.cache import cache


# Atomic increment (counter, rate limit)
cache.incr("api:hits:user:123")
# Decrement
cache.decr("api:hits:user:123")
```

### Per-Object Caching via Model Method
```python
class Order(models.Model):
    def cached_detail(self):
        key = f"order:order:{self.id}:detail"
        data = cache.get(key)
        if data is None:
            data = self.to_dict()
            cache.set(key, data, timeout=300)
        return data
```

## Cache Invalidation Patterns

| Pattern | When to Use | Pros | Cons |
|---|---|---|---|
| Delete on save | Most cases | Simple, safe | Cache miss on next read |
| Time-based (TTL) | Data that changes rarely | No invalidation code | Serves stale data until TTL |
| Version bump | When cached shape changes | Clean migration | Requires updating all readers |
| Tag-based | Groups of related keys | Bulk invalidation | Requires `django-redis` tags or custom impl |

## Common Pitfalls

| Pitfall | Fix |
|---|---|
| Stale cache after write | Delete (don't update) on save; use `post_save` signal |
| Cache stampede | Use lock (`cache.add`) or stale-while-revalidate |
| Caching personalized data by URL | Include user_id in the key; or don't cache |
| Caching without a TTL | Always set a TTL; "forever" caches cause silent staleness |
| Cache key collision across envs | Use `KEY_PREFIX` per environment |
| Caching large objects | Cache the serialized form, not the model instance; set size limits |
| Cache becomes the source of truth | Cache is a read optimization; DB is the source of truth |
| N+1 in cache repopulation | Batch cache repopulation with `get_many` / `set_many` |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Cache patterns | `rules/06-performance.md:10-14` mentions caching; this gives the patterns |
| Invalidation via signals | Aligns with `rules/06-performance.md:12` (use signals sparingly) |
| Redis backend | Aligns with `rules/06-performance.md:14` (django-redis for prod) |
| TTL discipline | Aligns with `rules/06-performance.md:13` (never cache forever) |

## Checklist
- [ ] Cache backend configured (Redis for prod, LocMem for tests)
- [ ] `KEY_PREFIX` set per environment
- [ ] Cache keys are deterministic and include all affecting variables
- [ ] TTL set explicitly on every `cache.set` (never "forever")
- [ ] Invalidation: delete on save, not set (avoids stale data)
- [ ] Stampede protection for high-traffic keys (lock or stale-while-revalidate)
- [ ] Personalized data includes user_id in the key (or not cached)
- [ ] No `cache_page` on authenticated endpoints
- [ ] Cache is not the source of truth (DB is)
- [ ] Invalidation tests cover the save -> miss -> repopulate cycle
