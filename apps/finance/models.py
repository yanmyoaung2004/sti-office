from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from core.models import BaseIDModel
from core.constants import INVOICE_STATUS, INVOICE_CATEGORY, PAYMENT_METHODS
from apps.users.models import User


class Invoice(BaseIDModel):
    enrollment = models.ForeignKey('students.Enrollment', on_delete=models.PROTECT)
    semester_index = models.IntegerField()  # Which semester this invoice is for
    category = models.CharField(max_length=20, choices=INVOICE_CATEGORY)
    amount_due = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=INVOICE_STATUS, default='UNPAID')
    due_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Invoice {self.id} - {self.enrollment} - Semester {self.semester_index}"

    class Meta:
        verbose_name = "Invoice"
        verbose_name_plural = "Invoices"
        unique_together = ('enrollment', 'semester_index', 'category')  # One invoice per semester/category per enrollment

    def save(self, *args, **kwargs):
        # Update status based on payment amount
        if self.amount_paid >= self.amount_due:
            self.status = 'PAID'
        elif self.amount_paid > 0:
            self.status = 'PARTIAL'
        else:
            self.status = 'UNPAID'
        super().save(*args, **kwargs)


class Payment(BaseIDModel):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    reference_number = models.CharField(max_length=100, unique=True)
    processed_by = models.ForeignKey(User, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment {self.id} - {self.invoice} - {self.amount}"

    class Meta:
        verbose_name = "Payment"
        verbose_name_plural = "Payments"
        ordering = ['-created_at']


# Signals to update invoice when payment is created
@receiver(post_save, sender='finance.Payment')
def update_invoice_on_payment(sender, instance, created, **kwargs):
    if created:
        invoice = instance.invoice
        invoice.amount_paid += instance.amount
        invoice.save()