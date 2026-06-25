# Skill: DRF Throttling

## When to Load
- Rate limiting endpoints
- Custom throttle classes

## Global Configuration
```python
# settings.py
REST_FRAMEWORK = {
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.UserRateThrottle",
        "rest_framework.throttling.AnonRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "user": "1000/hour",
        "anon": "100/hour",
        "login": "5/min",
        "password_reset": "3/hour",
    },
}
```

## Custom Throttle
```python
from rest_framework.throttling import ScopedRateThrottle


class LoginRateThrottle(ScopedRateThrottle):
    scope = "login"


class PasswordResetRateThrottle(ScopedRateThrottle):
    scope = "password_reset"
```

## Per-Endpoint
```python
class LoginView(APIView):
    throttle_classes = [LoginRateThrottle]
    permission_classes = [AllowAny]
```

## Checklist
- [ ] Anon and user throttles set globally
- [ ] Sensitive endpoints have stricter scopes
- [ ] Throttle rates documented in settings
- [ ] Tests verify 429 response