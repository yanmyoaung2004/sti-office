from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db import transaction
from django.utils import timezone
from .models import Exam, QuestionPaper, Result
from .serializers import ExamSerializer, QuestionPaperSerializer, ResultSerializer
from apps.students.models import Enrollment
from apps.users.models import User
from core.constants import EXAM_STATUS, QUESTION_PAPER_STATUS, RESULT_STATUS
from decimal import Decimal


class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all()
    serializer_class = ExamSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def set_paper(self, request, pk=None):
        """Mark exam as having question paper set"""
        exam = self.get_object()
        if exam.status != 'PLANNED':
            return Response(
                {'error': 'Only planned exams can have question paper set'},
                status=status.HTTP_400_BAD_REQUEST
            )
        exam.status = 'PAPER_SET'
        exam.save()
        return Response({'status': 'question paper set'})

    @action(detail=True, methods=['post'])
    def approve_paper(self, request, pk=None):
        """Approve question paper for exam"""
        exam = self.get_object()
        if exam.status != 'PAPER_SET':
            return Response(
                {'error': 'Only exams with question paper set can be approved'},
                status=status.HTTP_400_BAD_REQUEST
            )
        exam.status = 'APPROVED'
        exam.save()
        return Response({'status': 'exam approved'})


class QuestionPaperViewSet(viewsets.ModelViewSet):
    queryset = QuestionPaper.objects.all()
    serializer_class = QuestionPaperSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def review(self, request, pk=None):
        """Review question paper (approve or reject)"""
        question_paper = self.get_object()
        action = request.data.get('action')  # 'approve' or 'reject'
        
        if question_paper.status != 'SUBMITTED':
            return Response(
                {'error': 'Only submitted question papers can be reviewed'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if action == 'approve':
            question_paper.status = 'APPROVED'
        elif action == 'reject':
            question_paper.status = 'REJECTED'
        else:
            return Response(
                {'error': "Action must be 'approve' or 'reject'"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        question_paper.save()
        return Response({'status': f'question paper {action}ed'})


class ResultViewSet(viewsets.ModelViewSet):
    queryset = Result.objects.all()
    serializer_class = ResultSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def release(self, request, pk=None):
        """Release result after finance check"""
        result = self.get_object()
        
        if result.status != 'GENERATED':
            return Response(
                {'error': 'Only generated results can be released'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Finance check: see if student has unpaid invoice for current semester
        enrollment = result.enrollment
        current_semester = enrollment.current_semester
        
        try:
            # Check for any unpaid invoices in current semester
            unpaid_invoice = Invoice.objects.filter(
                enrollment=enrollment,
                semester_index=current_semester,
                status__in=['UNPAID', 'PARTIAL', 'OVERDUE']
            ).first()
            
            if unpaid_invoice:
                # Withhold result due to unpaid fees
                result.status = 'WITHHELD'
                result.save()
                return Response({
                    'status': 'result withheld',
                    'reason': f'Unpaid invoice found: {unpaid_invoice.id}'
                }, status=status.HTTP_200_OK)
            else:
                # Release result
                result.status = 'RELEASED'
                result.published_at = timezone.now()
                result.save()
                return Response({'status': 'result released'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': f'Error during finance check: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    @action(detail=False, methods=['get'])
    def withheld(self, request):
        """Get all withheld results"""
        withheld_results = Result.objects.filter(status='WITHHELD')
        serializer = self.get_serializer(withheld_results, many=True)
        return Response(serializer.data)