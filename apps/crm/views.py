from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Enquiry
from .serializers import EnquirySerializer
from apps.students.models import Student, Enrollment
from apps.intake.models import Intake


class EnquiryViewSet(viewsets.ModelViewSet):
    queryset = Enquiry.objects.all()
    serializer_class = EnquirySerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def convert_to_student(self, request, pk=None):
        """Convert an enquiry to a student and create enrollment"""
        enquiry = self.get_object()
        
        # Check if enquiry is in a state that allows conversion
        if enquiry.status not in ['CONTACTED', 'FOLLOW_UP']:
            return Response(
                {'error': 'Enquiry must be contacted or in follow-up to convert'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get required data from request
        student_data = request.data.get('student', {})
        intake_id = request.data.get('intake_id')
        
        if not intake_id:
            return Response(
                {'error': 'intake_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            intake = Intake.objects.get(id=intake_id)
        except Intake.DoesNotExist:
            return Response(
                {'error': 'Invalid intake_id'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create student record
        student = Student.objects.create(
            full_name=student_data.get('full_name', enquiry.name),
            nrc=student_data.get('nrc'),  # This should be provided
            email=student_data.get('email', enquiry.email),
            phone=student_data.get('phone', enquiry.phone),
            parent_name=student_data.get('parent_name'),
            parent_phone=student_data.get('parent_phone')
        )
        
        # Create enrollment
        enrollment = Enrollment.objects.create(
            student=student,
            intake=intake,
            current_semester=1,
            status='REG'  # Registered
        )
        
        # Update enquiry status
        enquiry.status = 'CONVERTED'
        enquiry.save()
        
        # Generate first invoice (Semester 1 Tuition)
        from apps.finance.models import Invoice
        from decimal import Decimal
        
        # This is a simplified version - in reality, you'd have a proper fee structure
        Invoice.objects.create(
            enrollment=enrollment,
            semester_index=1,
            category='TUITION',
            amount_due=Decimal('1000.00'),  # Placeholder amount
            amount_paid=Decimal('0.00'),
            status='UNPAID'
        )
        
        return Response({
            'message': 'Enquiry converted to student successfully',
            'student_id': student.id,
            'enrollment_id': enrollment.id
        }, status=status.HTTP_201_CREATED)