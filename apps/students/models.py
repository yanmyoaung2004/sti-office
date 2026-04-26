from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from core.models import BaseIDModel
from core.constants import ENROLLMENT_STATUS, REASON_CODES, SOP_FIELDS
from apps.users.models import User
from apps.academics.models import Major, Subject
from apps.intake.models import Intake


class Student(BaseIDModel):
    full_name = models.CharField(max_length=200)
    nrc = models.CharField(max_length=20, unique=True)  # National Registration Card
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    parent_name = models.CharField(max_length=200)
    parent_phone = models.CharField(max_length=20)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Student"
        verbose_name_plural = "Students"


class Enrollment(BaseIDModel):
    student = models.ForeignKey('Student', on_delete=models.PROTECT)
    intake = models.ForeignKey('intake.Intake', on_delete=models.PROTECT)
    current_semester = models.IntegerField(default=1)
    status = models.CharField(max_length=10, choices=ENROLLMENT_STATUS, default='REG')

    def __str__(self):
        return f"{self.student.full_name} - {self.intake.code} - Semester {self.current_semester}"

    class Meta:
        verbose_name = "Enrollment"
        verbose_name_plural = "Enrollments"
        unique_together = ('student', 'intake')  # A student can only enroll once in an intake


class EnrollmentSOPChecklist(models.Model):
    enrollment = models.OneToOneField(Enrollment, on_delete=models.CASCADE, primary_key=True)
    contract_signed = models.BooleanField(default=False)
    id_card_issued = models.BooleanField(default=False)
    parent_present = models.BooleanField(default=False)
    student_present = models.BooleanField(default=False)

    def __str__(self):
        return f"SOP Checklist for {self.enrollment}"

    class Meta:
        verbose_name = "Enrollment SOP Checklist"
        verbose_name_plural = "Enrollment SOP Checklists"


class StatusHistory(BaseIDModel):
    enrollment = models.ForeignKey('Enrollment', on_delete=models.CASCADE)
    old_status = models.CharField(max_length=10, choices=ENROLLMENT_STATUS)
    new_status = models.CharField(max_length=10, choices=ENROLLMENT_STATUS)
    reason_code = models.CharField(max_length=10, choices=REASON_CODES)
    comments = models.TextField(blank=True)
    changed_by = models.ForeignKey(User, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.enrollment}: {self.old_status} → {self.new_status} ({self.get_reason_code_display()})"

    class Meta:
        verbose_name = "Status History"
        verbose_name_plural = "Status Histories"
        ordering = ['-created_at']


# Signals to automatically create SOP checklist when enrollment is created
@receiver(post_save, sender='students.Enrollment')
def create_sop_checklist(sender, instance, created, **kwargs):
    if created:
        from .models import EnrollmentSOPChecklist
        EnrollmentSOPChecklist.objects.create(enrollment=instance)