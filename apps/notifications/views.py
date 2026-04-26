from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Notification
from .serializers import NotificationSerializer
from .services import NotificationService


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Users can only see their own notifications
        return Notification.objects.filter(user=self.request.user)

    @action(detail=True, methods=['patch'])
    def mark_as_read(self, request, pk=None):
        notification = self.get_object()
        notification.is_read = True
        notification.save()
        return Response({'status': 'notification marked as read'})

    @action(detail=False, methods=['post'])
    def mark_all_as_read(self, request):
        Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
        return Response({'status': 'all notifications marked as read'})

    @action(detail=False, methods=['get'])
    def unread_count(self, request):
        count = Notification.objects.filter(user=request.user, is_read=False).count()
        return Response({'unread_count': count})

    @action(detail=False, methods=['post'])
    def send_exam_reminder(self, request):
        """Trigger exam reminder notifications"""
        days_before = request.data.get('days_before', 7)
        notification_ids = NotificationService.send_exam_reminder_notification(days_before)
        return Response({
            'message': f'Exam reminders sent for exams in {days_before} days',
            'notification_ids': notification_ids
        })

    @action(detail=False, methods=['post'])
    def send_overdue_notifications(self, request):
        """Trigger overdue payment notifications"""
        notification_ids = NotificationService.send_overdue_payment_notification()
        return Response({
            'message': 'Overdue payment notifications sent',
            'notification_ids': notification_ids
        })