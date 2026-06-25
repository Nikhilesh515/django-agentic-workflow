# Skill: DRF Pagination

## When to Load
- Configuring pagination
- Customizing page size
- Implementing cursor pagination

## PageNumberPagination
```python
# settings.py
REST_FRAMEWORK = {
    "DEFAULT_PAGINATION_CLASS": "apps.common.pagination.StandardPagination",
    "PAGE_SIZE": 20,
}


# apps/common/pagination.py
from rest_framework.pagination import PageNumberPagination


class StandardPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 100
```

## CursorPagination (for large datasets)
```python
from rest_framework.pagination import CursorPagination


class MessageCursorPagination(CursorPagination):
    page_size = 50
    ordering = "-created_at"
    cursor_query_param = "cursor"
```

## Checklist
- [ ] Pagination class set globally
- [ ] `max_page_size` enforced
- [ ] `ordering` set explicitly for cursor pagination
- [ ] Response shape documented in OpenAPI