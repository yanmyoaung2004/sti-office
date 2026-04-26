from django.db import models
from core.models import BaseIDModel
from core.constants import INTAKE_STATUS, ACADEMIC_EVENT_TYPES
from apps.academics.models import Major


class Intake(BaseIDModel):
    major = models.ForeignKey(Major, on_delete=models.CASCADE)
    code = models.CharField(max_length=20, unique=True)  # e.g., CS-2026-JAN
    start_date = models.DateField()
    end_date = models.DateField()
    capacity = models.IntegerField()
    status = models.CharField(max_length=20, choices=INTAKE_STATUS, default='PLAN')

    def __str__(self):
        return f"{self.major.name} - {self.code}"

    class Meta:
        verbose_name = "Intake"
        verbose_name_plural = "Intakes"
        ordering = ['-start_date']


class AcademicEvent(BaseIDModel):
    intake = models.ForeignKey(Intake, on_delete=models.CASCADE)
    event_type = models.CharField(max_length=20, choices=ACADEMIC_EVENT_TYPES)
    date_start = models.DateField()
    date_end = models.DateField(null=True, blank=True)  # For multi-day events

    def __str__(self):
        return f"{self.intake.code} - {self.get_event_type_display()} on {self.date_start}"

    class Meta:
        verbose_name = "Academic Event"
        verbose_name_plural = "Academic Events"