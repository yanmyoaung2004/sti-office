from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db import transaction
from .models import Invoice, Payment
from .serializers import InvoiceSerializer, PaymentSerializer
from apps.students.models import Enrollment
from apps.users.models import User
from core.constants import INVOICE_STATUS
from decimal import Decimal


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'])
    def generate_semester_invoices(self, request):
        """Generate invoices for a semester for all active enrollments"""
        enrollment_ids = request.data.get('enrollment_ids', [])
        semester_index = request.data.get('semester_index')
        category = request.data.get('category', 'TUITION')
        amount_due = request.data.get('amount_due')
        
        if not all([enrollment_ids, semester_index, amount_due]):
            return Response(
                {'error': 'enrollment_ids, semester_index, and amount_due are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        invoices_created = []
        for enrollment_id in enrollment_ids:
            try:
                enrollment = Enrollment.objects.get(id=enrollment_id)
                # Check if invoice already exists for this enrollment/semester/category
                if not Invoice.objects.filter(
                    enrollment=enrollment,
                    semester_index=semester_index,
                    category=category
                ).exists():
                    invoice = Invoice.objects.create(
                        enrollment=enrollment,
                        semester_index=semester_index,
                        category=category,
                        amount_due=Decimal(str(amount_due)),
                        amount_paid=Decimal('0.00'),
                        status='UNPAID'
                    )
                    invoices_created.append(invoice.id)
            except Enrollment.DoesNotExist:
                pass  # Skip invalid enrollment IDs
        
        return Response({
            'message': f'Generated {len(invoices_created)} invoices',
            'invoice_ids': invoices_created
        }, status=status.HTTP_201_CREATED)


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request):
        """Process a payment with validation"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        invoice_id = serializer.validated_data['invoice'].id
        amount = serializer.validated_data['amount']
        reference_number = serializer.validated_data['reference_number']
        
        # Validate invoice exists and is not already fully paid
        try:
            invoice = Invoice.objects.get(id=invoice_id)
        except Invoice.DoesNotExist:
            return Response(
                {'error': 'Invoice not found'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if reference number is unique
        if Payment.objects.filter(reference_number=reference_number).exists():
            return Response(
                {'error': 'Reference number must be unique'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if invoice is already paid
        if invoice.status == 'PAID':
            return Response(
                {'error': 'Invoice is already paid'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if payment amount doesn't exceed remaining balance
        remaining_balance = invoice.amount_due - invoice.amount_paid
        if amount > remaining_balance:
            return Response(
                {'error': f'Payment amount exceeds remaining balance of {remaining_balance}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Process payment within transaction
        try:
            with transaction.atomic():
                payment = Payment.objects.create(
                    invoice=invoice,
                    amount=amount,
                    method=serializer.validated_data['method'],
                    reference_number=reference_number,
                    processed_by=request.user
                )
                
                # Update invoice (triggered by signal)
                invoice.refresh_from_db()
                
                # Check if this payment triggers activation (semester 1 tuition paid)
                if (invoice.semester_index == 1 and 
                    invoice.category == 'TUITION' and 
                    invoice.status == 'PAID'):
                    # Activate the enrollment
                    enrollment = invoice.enrollment
                    old_status = enrollment.status
                    enrollment.status = 'ACT'  # Active
                    enrollment.save()
                    
                    # Create status history for activation
                    from apps.students.models import StatusHistory
                    StatusHistory.objects.create(
                        enrollment=enrollment,
                        old_status=old_status,
                        new_status=enrollment.status,
                        reason_code='FIN',  # Financial activation
                        changed_by=request.user
                    )
                
                return Response(PaymentSerializer(payment).data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response(
                {'error': f'Payment processing failed: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    @action(detail=False, methods=['get'])
    def overdue(self, request):
        """Get overdue invoices"""
        from django.utils import timezone
        overdue_invoices = Invoice.objects.filter(
            status__in=['UNPAID', 'PARTIAL'],
            due_date__lt=timezone.now().date()
        )
        serializer = self.get_serializer(overdue_invoices, many=True)
        return Response(serializer.data)