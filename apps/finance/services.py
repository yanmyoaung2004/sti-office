from decimal import Decimal
from .models import Invoice
from apps.students.models import Enrollment
from apps.academics.models import Subject


class InvoiceService:
    """Service class for invoice-related operations"""
    
    @staticmethod
    def generate_semester_invoice(enrollment, semester_index, category, amount_due=None):
        """Generate a semester invoice for an enrollment"""
        # Check if invoice already exists
        existing_invoice = Invoice.objects.filter(
            enrollment=enrollment,
            semester_index=semester_index,
            category=category
        ).first()
        
        if existing_invoice:
            return existing_invoice
        
        # If amount not provided, calculate based on some logic
        if amount_due is None:
            # This is where you'd implement your fee calculation logic
            # For now, using placeholder values
            if category == 'TUITION':
                amount_due = Decimal('1000.00')  # Placeholder tuition fee
            elif category == 'EXAM':
                amount_due = Decimal('200.00')   # Placeholder exam fee
            else:
                amount_due = Decimal('0.00')
        
        invoice = Invoice.objects.create(
            enrollment=enrollment,
            semester_index=semester_index,
            category=category,
            amount_due=amount_due,
            amount_paid=Decimal('0.00'),
            status='UNPAID'
        )
        
        return invoice
    
    @staticmethod
    def generate_subject_exam_invoices(enrollment, semester_index):
        """Generate exam invoices for all subjects in a semester"""
        # Get subjects for this semester from the student's major
        major = enrollment.intake.major
        subjects = Subject.objects.filter(major=major, semester_index=semester_index)
        
        invoices = []
        for subject in subjects:
            invoice = InvoiceService.generate_semester_invoice(
                enrollment=enrollment,
                semester_index=semester_index,
                category='EXAM',
                amount_due=Decimal('50.00')  # Per subject exam fee
            )
            invoices.append(invoice)
        
        return invoices