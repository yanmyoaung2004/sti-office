from django.db import models
from core.models import BaseIDModel
from core.constants import ENQUIRY_STATUS
from apps.academics.models import Major


class Enquiry(BaseIDModel):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    interested_major = models.ForeignKey(Major, on_delete=models.PROTECT)
    status = models.CharField(max_length=20, choices=ENQUIRY_STATUS, default='NEW')
    follow_up_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} - {self.get_status_display()}"

    class Meta:
        verbose_name = "Enquiry"
        verbose_name_plural = "Enquiries"
        ordering = ['-created_at']