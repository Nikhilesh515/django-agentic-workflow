# Database Transaction Rules

## Atomic Blocks
- Use `transaction.atomic()` for any multi-write operation.
- Wrap create + update + delete sequences in a single atomic block.
- Use `with transaction.atomic():` (context manager), not the decorator, in service code.
- The decorator `@transaction.atomic` is acceptable on viewset actions.
- Never rely on autocommit for multi-statement consistency.

## Granularity
- Keep atomic blocks as small as possible (shorter locks, less contention).
- Do NOT wrap read-only operations in `transaction.atomic()` (no benefit, holds connections).
- Do NOT call external services (HTTP, Celery tasks, email) inside an atomic block — use `transaction.on_commit()` (see below).
- Do NOT hold a transaction open across a user input or a long computation.

## Savepoints
- Use `transaction.savepoint()` for partial rollbacks within a larger atomic block.
- Pattern: create savepoint, attempt risky operation, on failure roll back to savepoint and continue.
- Never use savepoints as a substitute for validation — validate before the write.

## select_for_update
- Use `select_for_update()` on querysets when you need to lock rows for the duration of a transaction.
- Always use within `transaction.atomic()` (locks are released on commit/rollback).
- Use `of=("related_model",)` to lock only the rows you modify, not joined rows.
- Use `skip_locked=True` for queue-style operations (don't block on locked rows).
- Never use `select_for_update()` without `atomic()` — the lock is meaningless.

## on_commit Hooks
- Use `transaction.on_commit(callback)` for side-effects that should only fire if the transaction commits.
- Use for: sending emails, dispatching Celery tasks, invalidating caches, webhook calls.
- Never call external services inline within `transaction.atomic()` — the transaction may still roll back.
- `on_commit` callbacks run after commit, outside the transaction, and cannot roll back the DB.
- Callbacks must be idempotent (they run in the same process; a crash after commit but before callback = lost callback).

## Avoiding Long Transactions
- No `time.sleep()`, `input()`, or network calls inside an atomic block.
- No iteration over large querysets inside an atomic block (use batched atomic blocks).
- For bulk operations: process in batches (e.g., 1000 rows per atomic block), not one giant transaction.
- Use `iterator()` on large querysets to avoid loading all rows into memory.

## Race Conditions
- Identify race conditions: read-modify-write cycles on shared state.
- Resolve with `select_for_update()` (pessimistic) or `F()` expressions (optimistic, atomic counter).
- For counters: `Model.objects.filter(pk=pk).update(count=F("count") + 1)` — atomic, no lock needed.
- For unique constraints: rely on the database `UniqueConstraint` and catch `IntegrityError`, not a check-then-insert.
- For "check then act" patterns: use `select_for_update()` or a unique constraint, never a plain `if not exists`.

## Nested Transactions
- Django emulates nested transactions with savepoints inside `atomic()`.
- An exception inside a nested `atomic()` rolls back to the savepoint, not the outer transaction.
- Do NOT catch the exception inside the inner block if you want the outer to roll back too.

## Migrations & Transactions
- Schema migrations: Django runs each migration in a transaction (on databases that support DDL transactions).
- Data migrations in `RunPython`: use `schema_editor` carefully; large data migrations should run in batches.
- For large data migrations: set `atomic = False` on the migration and handle transactions manually per batch.
- Never run a long-running data migration inside a single transaction (locks the table).

## Connection Management
- Use `CONN_MAX_AGE` for persistent connections in production (e.g., 60s).
- Set `CONN_HEALTH_CHECKS = True` (Django 4.1+) to recycle dead connections.
- Monitor connection pool usage; too many open connections = connection exhaustion.
- Never open a raw `psycopg2` connection alongside Django's — use Django's connection.

## Testing
- Tests using `TestCase` run inside a transaction that is rolled back (fast, isolated).
- Tests using `TransactionTestCase` do NOT — needed for testing transactional behavior, `on_commit`, or raw SQL.
- For `on_commit` testing: use `captureOnCommitCallbacks` context manager (Django 4.0+).
- Never assert on commit side-effects without `captureOnCommitCallbacks` or `TransactionTestCase`.

## Never
- Never catch `IntegrityError` and continue inside the same atomic block (the transaction is broken).
- Never use `transaction.atomic()` to "be safe" without understanding what it costs (locks, deadlocks).
- Never assume autocommit across multiple ORM calls.
- Never dispatch a Celery task synchronously inside `atomic()` expecting the DB state to be visible — the task may run before commit. Use `transaction.on_commit(lambda: task.delay())`.
