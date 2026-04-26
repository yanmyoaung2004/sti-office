from django.db import models
from core.models import BaseIDModel
from apps.users.models import User


class AuditLog(BaseIDModel):
    """Generic audit log for tracking changes to any model"""
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=50)  # CREATE, UPDATE, DELETE, etc.
    model_name = models.CharField(max_length=100)  # Name of the model affected
    object_id = models.CharField(max_length=50)  # ID of the object affected
    object_repr = models.CharField(max_length=200)  # String representation of the object
    changes = models.JSONField(default=dict, blank=True)  # Store changes as JSON
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)

    def __str__(self):
        return f"{self.action} on {self.model_name} {self.object_id} by {self.user}"

    class Meta:
        verbose_name = "Audit Log"
        verbose_name_plural = "Audit Logs"
        ordering = ['-timestamp']