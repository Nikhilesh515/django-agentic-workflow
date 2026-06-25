# Skill: Django Admin

## When to Load
- Registering models in admin (required by `rules/01-django-core.md:48`).
- Customizing list views, filters, actions, inlines.
- Overriding admin permissions or querysets.
- Building admin dashboards or custom admin views.

## Key Patterns

### Basic Registration
```python
# apps/order/admin.py
from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "status", "total", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("id", "user__email")
    ordering = ("-created_at",)
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "created_at"
```

### List Display with Related Fields
```python
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user_email", "status", "total")

    @admin.display(description="User email", ordering="user__email")
    def user_email(self, obj):
        return obj.user.email
```
- Use `ordering="user__email"` to enable DB-level sorting (avoids Python sort).
- Use `select_related` in `get_queryset` to avoid N+1 for related fields in `list_display`.

### Queryset Optimization
```python
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_select_related = ("user", "user__profile")  # declarative

    # or programmatic
    def get_queryset(self, request):
        return super().get_queryset(request).select_related("user").prefetch_related("items")
```

### Inlines
```python
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    autocomplete_fields = ("product",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = (OrderItemInline,)
```
- Use `TabularInline` for compact layouts, `StackedInline` for complex objects.
- Set `extra = 0` if the user rarely adds new inline rows.
- Use `autocomplete_fields` for FK fields with large querysets (requires search on the related admin).

### Custom Actions
```python
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    actions = ("mark_as_shipped",)

    @admin.action(description="Mark selected orders as shipped")
    def mark_as_shipped(self, request, queryset):
        updated = queryset.update(status="shipped")
        self.message_user(request, f"{updated} orders marked as shipped.")
```
- Actions should use `queryset.update()` for bulk efficiency, not a loop.
- For actions that need per-instance logic, use a loop with `transaction.atomic()` (see `rules/12-database-transactions.md`).

### Permission Scoping
```python
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(user=request.user)
```
- Override `get_queryset` to scope data by the logged-in user.
- Override `has_module_permission`, `has_view_permission`, `has_change_permission`, `has_delete_permission` for fine-grained access.

### Read-Only Fields
```python
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    readonly_fields = ("created_at", "updated_at", "total")

    def get_readonly_fields(self, request, obj=None):
        if obj and not request.user.is_superuser:
            return self.readonly_fields + ("status",)
        return self.readonly_fields
```
- Audit columns (`created_at`, `updated_at`) are always read-only (see `rules/01-django-core.md:50`).
- Make fields conditionally read-only based on user role or object state.

### Autocomplete Fields
```python
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    autocomplete_fields = ("user",)

# The related model must have search_fields defined
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    search_fields = ("email", "first_name", "last_name")
```
- Use `autocomplete_fields` instead of raw FK dropdowns for large related querysets.

### Custom Admin Views
```python
from django.urls import path
from django.shortcuts import render


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("dashboard/", self.admin_site.admin_view(self.dashboard_view), name="order_dashboard"),
        ]
        return custom_urls + urls

    def dashboard_view(self, request):
        context = dict(self.admin_site.each_context(request), title="Orders Dashboard")
        return render(request, "admin/order/dashboard.html", context)
```
- Wrap custom views with `self.admin_site.admin_view()` to enforce admin permissions.

### Admin Site Customization
```python
# apps/config/admin.py
from django.contrib import admin


admin.site.site_header = "My Project Admin"
admin.site.site_title = "My Project Admin Portal"
admin.site.index_title = "Welcome to My Project"
```

## Common Pitfalls

| Pitfall | Fix |
|---|---|
| N+1 in `list_display` with related fields | Use `list_select_related` or `get_queryset` override |
| Slow admin list on large tables | Add `list_filter`, `search_fields`, `date_hierarchy` to narrow queries |
| Raw FK dropdown on large table | Use `autocomplete_fields` |
| `extra=3` on inlines wasting space | Set `extra = 0` or `extra = 1` |
| Users seeing all data | Override `get_queryset` to scope by user |
| Missing `readonly_fields` for audit columns | Always include `created_at`, `updated_at` |

## Relationship to This Workspace

| This skill | Replaces / extends |
|---|---|
| Admin registration patterns | `rules/01-django-core.md:47-50` mandates registration but gives no customization guidance |
| Queryset optimization | Aligns with `rules/06-performance.md:4` (no N+1) |
| Permission scoping | Aligns with `rules/04-security.md:10` (object-level permissions) |

## Checklist
- [ ] Model registered with `@admin.register` (not `admin.site.register`)
- [ ] `list_display`, `list_filter`, `search_fields` set
- [ ] `readonly_fields` includes `created_at`, `updated_at`
- [ ] `list_select_related` or `get_queryset` override for related fields in `list_display`
- [ ] `autocomplete_fields` for FK fields with large querysets
- [ ] `get_queryset` scoped by user if non-superusers should see limited data
- [ ] Custom actions use `queryset.update()` for bulk efficiency
- [ ] Custom views wrapped with `admin_site.admin_view()`
