from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Intake, AcademicEvent
from .serializers import IntakeSerializer, AcademicEventSerializer


class IntakeViewSet(viewsets.ModelViewSet):
    queryset = Intake.objects.all()
    serializer_class = IntakeSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def open_intake(self, request, pk=None):
        intake = self.get_object()
        if intake.status != 'PLAN':
            return Response(
                {'error': 'Only planned intakes can be opened'},
                status=status.HTTP_400_BAD_REQUEST
            )
        intake.status = 'OPEN'
        intake.save()
        return Response({'status': 'intake opened'})

    @action(detail=True, methods=['post'])
    def close_intake(self, request, pk=None):
        intake = self.get_object()
        if intake.status != 'OPEN':
            return Response(
                {'error': 'Only open intakes can be closed'},
                status=status.HTTP_400_BAD_REQUEST
            )
        intake.status = 'CLOSED'
        intake.save()
        return Response({'status': 'intake closed'})


class AcademicEventViewSet(viewsets.ModelViewSet):
    queryset = AcademicEvent.objects.all()
    serializer_class = AcademicEventSerializer
    permission_classes = [permissions.IsAuthenticated]