from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db import transaction
from .models import Student, Enrollment, EnrollmentSOPChecklist, StatusHistory
from .serializers import StudentSerializer, EnrollmentSerializer, EnrollmentSOPChecklistSerializer, StatusHistorySerializer
from apps.intake.models import Intake
from apps.finance.models import Invoice
from apps.users.models import User
from core.constants import ENROLLMENT_STATUS, REASON_CODES
from decimal import Decimal


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [permissions.IsAuthenticated]


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """Activate enrollment after first tuition payment"""
        enrollment = self.get_object()
        
        # Check if it's semester 1 tuition invoice that's paid
        try:
            invoice = Invoice.objects.get(
                enrollment=enrollment,
                semester_index=1,
                category='TUITION'
            )
        except Invoice.DoesNotExist:
            return Response(
                {'error': 'Semester 1 tuition invoice not found'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if invoice.status != 'PAID':
            return Response(
                {'error': 'Semester 1 tuition must be paid to activate'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Update enrollment status
        old_status = enrollment.status
        enrollment.status = 'ACT'  # Active
        enrollment.save()
        
        # Create status history
        StatusHistory.objects.create(
            enrollment=enrollment,
            old_status=old_status,
            new_status=enrollment.status,
            reason_code='ACA',  # Academic activation
            changed_by=request.user
        )
        
        return Response({'status': 'enrollment activated'})

    @action(detail=True, methods=['post'])
    def promote(self, request, pk=None):
        """Promote student to next semester"""
        enrollment = self.get_object()
        
        # Check SOP requirements
        try:
            sop = enrollment.sopchecklist
            if not (sop.contract_signed and sop.parent_present):
                return Response(
                    {'error': 'SOP requirements not met: contract must be signed and parent must be present'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except EnrollmentSOPChecklist.DoesNotExist:
            return Response(
                {'error': 'SOP checklist not found'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if next semester invoice is paid
        next_semester = enrollment.current_semester + 1
        try:
            next_invoice = Invoice.objects.get(
                enrollment=enrollment,
                semester_index=next_semester,
                category='TUITION'
            )
            if next_invoice.status != 'PAID':
                return Response(
                    {'error': f'Semester {next_semester} tuition must be paid for promotion'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except Invoice.DoesNotExist:
            # Generate next semester invoice if it doesn't exist
            from apps.finance.services import InvoiceService
            next_invoice = InvoiceService.generate_semester_invoice(enrollment, next_semester, 'TUITION')
        
        # Update enrollment
        old_status = enrollment.status
        old_semester = enrollment.current_semester
        enrollment.current_semester = next_semester
        enrollment.save()
        
        # Create status history
        StatusHistory.objects.create(
            enrollment=enrollment,
            old_status=old_status,
            new_status=enrollment.status,
            reason_code='ACA',  # Academic promotion
            changed_by=request.user,
            comments=f'Promoted from semester {old_semester} to {next_semester}'
        )
        
        return Response({'status': f'promoted to semester {next_semester}'})

    @action(detail=True, methods=['post'])
    def interrupt(self, request, pk=None):
        """Interrupt enrollment"""
        enrollment = self.get_object()
        reason_code = request.data.get('reason_code', 'REQ')
        
        if reason_code not in dict(REASON_CODES):
            return Response(
                {'error': 'Invalid reason code'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        old_status = enrollment.status
        enrollment.status = 'INT'  # Interrupted
        enrollment.save()
        
        # Create status history
        StatusHistory.objects.create(
            enrollment=enrollment,
            old_status=old_status,
            new_status=enrollment.status,
            reason_code=reason_code,
            changed_by=request.user,
            comments=request.data.get('comments', '')
        )
        
        # Void future invoices
        Invoice.objects.filter(
            enrollment=enrollment,
            semester_index__gt=enrollment.current_semester
        ).update(amount_due=0, status='VOIDED')  # Assuming we have a VOIDED status
        
        return Response({'status': 'enrollment interrupted'})

    @action(detail=True, methods=['post'])
    def dropout(self, request, pk=None):
        """Drop enrollment permanently"""
        enrollment = self.get_object()
        reason_code = request.data.get('reason_code', 'REQ')
        
        if reason_code not in dict(REASON_CODES):
            return Response(
                {'error': 'Invalid reason code'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        old_status = enrollment.status
        enrollment.status = 'DRP'  # Dropped
        enrollment.save()
        
        # Create status history
        StatusHistory.objects.create(
            enrollment=enrollment,
            old_status=old_status,
            new_status=enrollment.status,
            reason_code=reason_code,
            changed_by=request.user,
            comments=request.data.get('comments', '')
        )
        
        # Void all future invoices
        Invoice.objects.filter(
            enrollment=enrollment,
            semester_index__gte=enrollment.current_semester
        ).update(amount_due=0, status='VOIDED')
        
        return Response({'status': 'enrollment dropped'})

    @action(detail=True, methods=['post'])
    def rejoin(self, request, pk=None):
        """Rejoin after interruption"""
        enrollment = self.get_object()
        
        # Can only rejoin if interrupted, not dropped
        if enrollment.status != 'INT':
            return Response(
                {'error': 'Only interrupted enrollments can be rejoined'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Validate SOP again
        try:
            sop = enrollment.sopchecklist
            if not (sop.contract_signed and sop.parent_present):
                return Response(
                    {'error': 'SOP requirements not met: contract must be signed and parent must be present'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except EnrollmentSOPChecklist.DoesNotExist:
            return Response(
                {'error': 'SOP checklist not found'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        old_status = enrollment.status
        enrollment.status = 'ACT'  # Active again
        enrollment.save()
        
        # Create status history
        StatusHistory.objects.create(
            enrollment=enrollment,
            old_status=old_status,
            new_status=enrollment.status,
            reason_code='REQ',  # Rejoined by request
            changed_by=request.user,
            comments=request.data.get('comments', '')
        )
        
        return Response({'status': 'enrollment rejoined'})


class EnrollmentSOPChecklistViewSet(viewsets.ModelViewSet):
    queryset = EnrollmentSOPChecklist.objects.all()
    serializer_class = EnrollmentSOPChecklistSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['patch'])
    def update_checklist(self, request, pk=None):
        sop = self.get_object()
        for field in ['contract_signed', 'id_card_issued', 'parent_present', 'student_present']:
            if field in request.data:
                setattr(sop, field, request.data[field])
        sop.save()
        return Response({'status': 'SOP checklist updated'})


class StatusHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = StatusHistory.objects.all()
    serializer_class = StatusHistorySerializer
    permission_classes = [permissions.IsAuthenticated]