from django.db import models
from django.utils import timezone
import uuid


class BaseIDModel(models.Model):
    """Abstract base model with custom ID field"""
    id = models.CharField(
        max_length=20,
        primary_key=True,
        editable=False,
        unique=True
    )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.id:
            # Generate ID based on model class name
            prefix = self.__class__.__name__[:2].upper()
            # This is a simplified version - in production you'd want a more robust ID generation
            self.id = f"{prefix}-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)