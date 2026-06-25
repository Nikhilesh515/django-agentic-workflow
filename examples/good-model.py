import uuid

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.common.models import ActiveManager, TimestampedModel


class Customer(TimestampedModel):
    """Customer account."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(_("email"), unique=True)
    full_name = models.CharField(_("full name"), max_length=255)
    is_active = models.BooleanField(_("active"), default=True)

    objects = models.Manager()
    active = ActiveManager()

    class Meta:
        verbose_name = _("customer")
        verbose_name_plural = _("customers")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["email"]),
            models.Index(fields=["is_active", "-created_at"]),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["email"],
                name="unique_customer_email",
            ),
        ]

    def __str__(self) -> str:
        return self.full_name