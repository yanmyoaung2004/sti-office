from rest_framework import serializers
from .models import Intake, AcademicEvent
from apps.academics.models import Major


class IntakeSerializer(serializers.ModelSerializer):
    major = serializers.PrimaryKeyRelatedField(queryset=Major.objects.all())
    major_name = serializers.CharField(source='major.name', read_only=True)

    class Meta:
        model = Intake
        fields = ['id', 'major', 'major_name', 'code', 'start_date', 'end_date', 
                 'capacity', 'status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class AcademicEventSerializer(serializers.ModelSerializer):
    intake = serializers.PrimaryKeyRelatedField(queryset=Intake.objects.all())
    intake_code = serializers.CharField(source='intake.code', read_only=True)

    class Meta:
        model = AcademicEvent
        fields = ['id', 'intake', 'intake_code', 'event_type', 'date_start', 
                 'date_end', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']