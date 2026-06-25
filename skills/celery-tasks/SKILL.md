# Skill: Celery Tasks

## When to Load
- Creating async tasks
- Scheduled jobs (celery beat)
- Long-running operations

## Task Pattern
```python
from celery import shared_task
from django.core.mail import send_mail
import logging

logger = logging.getLogger(__name__)


@shared_task(
    bind=True,
    max_retries=3,
    default_retry_delay=60,
    autoretry_for=(ConnectionError,),
)
def send_welcome_email(self, user_id: int) -> dict:
    try:
        user = User.objects.get(id=user_id)
        send_mail(
            subject="Welcome",
            message=f"Hi {user.first_name}",
            from_email="noreply@example.com",
            recipient_list=[user.email],
        )
        return {"status": "sent", "user_id": user_id}
    except User.DoesNotExist:
        logger.error("User %s not found", user_id)
        return {"status": "skipped", "reason": "user_not_found"}
```

## Beat Schedule
```python
# settings.py
CELERY_BEAT_SCHEDULE = {
    "cleanup-expired-sessions": {
        "task": "apps.user.tasks.cleanup_expired_sessions",
        "schedule": crontab(hour=3, minute=0),
    },
}
```

## Checklist
- [ ] `bind=True` for retry access
- [ ] `max_retries` and `default_retry_delay` set
- [ ] `autoretry_for` for transient errors
- [ ] Idempotent (safe to retry)
- [ ] Logging at start/end
- [ ] No DB writes in tight loops