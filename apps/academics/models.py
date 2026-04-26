from django.db import models
from core.models import BaseIDModel


class Major(BaseIDModel):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    total_semesters = models.IntegerField()
    duration_months = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.code})"

    class Meta:
        verbose_name = "Major"
        verbose_name_plural = "Majors"


class Subject(BaseIDModel):
    major = models.ForeignKey(Major, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    semester_index = models.IntegerField()  # 1-based index
    credit_hours = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.code})"

    class Meta:
        verbose_name = "Subject"
        verbose_name_plural = "Subjects"
        unique_together = ('major', 'semester_index')  # Each subject per semester in a major is unique