# Performance Rules

## Database
- Every queryset that traverses a relationship must use `select_related` (ForeignKey) or `prefetch_related` (M2M/reverse FK).
- Never query in a loop. Use bulk operations.
- Add database indexes for fields used in `filter()`, `order_by()`, `unique_together`.
- Use `EXPLAIN ANALYZE` to verify slow queries.
- Pagination mandatory for list endpoints (no unbounded querysets).

## Caching
- Use `cache` framework for expensive computations.
- Cache invalidation on model save via signals (use sparingly).
- Set cache TTLs explicitly; never cache forever.
- Use `django-redis` for production.

## Serializers
- Don't load all related fields when only IDs are needed.
- Use `SerializerMethodField` carefully - they disable prefetch optimization.
- Use `Prefetch` with custom `queryset` to filter prefetched data.

## Async
- Use Celery for tasks > 200ms or that hit external services.
- Never block request cycle with external API calls.
- Use `select_for_update()` for race-condition-prone updates.

## API
- Response compression (gzip) enabled in production.
- Use `STATIC_ROOT` and CDN for static assets.
- Set `Cache-Control` headers on cacheable endpoints.

## Profiling
- Use `django-silk` or `django-debug-toolbar` in dev only.
- Profile before optimizing; don't guess.
- Document performance budgets per endpoint.