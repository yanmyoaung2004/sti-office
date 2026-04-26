from django.db import models
from core.models import BaseIDModel
from apps.users.models import User, Department


class Staff(BaseIDModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.PROTECT)
    position = models.CharField(max_length=100)
    hire_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.employee_id}"

    class Meta:
        verbose_name = "Staff"
        verbose_name_plural = "Staff Members"


class Training(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.staff.user.get_full_name()} - {self.title}"

    class Meta:
        verbose_name = "Training"
        verbose_name_plural = "Trainings"