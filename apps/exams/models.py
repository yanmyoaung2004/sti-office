from django.db import models
from core.models import BaseIDModel
from core.constants import EXAM_STATUS, QUESTION_PAPER_STATUS, RESULT_STATUS
from apps.intake.models import Intake
from apps.academics.models import Subject
from apps.students.models import Enrollment


class Exam(BaseIDModel):
    intake = models.ForeignKey(Intake, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    exam_date = models.DateField()
    status = models.CharField(max_length=20, choices=EXAM_STATUS, default='PLANNED')

    def __str__(self):
        return f"{self.subject.name} Exam for {self.intake.code} on {self.exam_date}"

    class Meta:
        verbose_name = "Exam"
        verbose_name_plural = "Exams"
        unique_together = ('intake', 'subject')  # One exam per subject per intake


class QuestionPaper(BaseIDModel):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    submitted_by = models.ForeignKey('users.User', on_delete=models.PROTECT)
    status = models.CharField(max_length=20, choices=QUESTION_PAPER_STATUS, default='SUBMITTED')
    file_url = models.URLField(max_length=500)

    def __str__(self):
        return f"Question Paper for {self.exam} - {self.get_status_display()}"

    class Meta:
        verbose_name = "Question Paper"
        verbose_name_plural = "Question Papers"


class Result(BaseIDModel):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks = models.DecimalField(max_digits=5, decimal_places=2)  # Assuming marks out of 100
    grade = models.CharField(max_length=5)  # A, B, C, D, F or similar
    status = models.CharField(max_length=20, choices=RESULT_STATUS, default='GENERATED')
    published_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Result for {self.enrollment} - {self.subject.name}: {self.marks} ({self.grade})"

    class Meta:
        verbose_name = "Result"
        verbose_name_plural = "Results"
        unique_together = ('enrollment', 'subject')  # One result per subject per enrollment