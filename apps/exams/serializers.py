from rest_framework import serializers
from .models import Exam, QuestionPaper, Result
from apps.intake.models import Intake
from apps.academics.models import Subject
from apps.students.models import Enrollment


class ExamSerializer(serializers.ModelSerializer):
    intake = serializers.PrimaryKeyRelatedField(queryset=Intake.objects.all())
    intake_code = serializers.CharField(source='intake.code', read_only=True)
    subject = serializers.PrimaryKeyRelatedField(queryset=Subject.objects.all())
    subject_name = serializers.CharField(source='subject.name', read_only=True)

    class Meta:
        model = Exam
        fields = ['id', 'intake', 'intake_code', 'subject', 'subject_name', 
                 'exam_date', 'status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class QuestionPaperSerializer(serializers.ModelSerializer):
    exam = serializers.PrimaryKeyRelatedField(queryset=Exam.objects.all())
    exam_details = serializers.CharField(source='exam.__str__', read_only=True)
    submitted_by = serializers.PrimaryKeyRelatedField(queryset='users.User.objects.all()')
    submitted_by_name = serializers.CharField(source='submitted_by.get_full_name', read_only=True)

    class Meta:
        model = QuestionPaper
        fields = ['id', 'exam', 'exam_details', 'submitted_by', 'submitted_by_name', 
                 'status', 'file_url', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ResultSerializer(serializers.ModelSerializer):
    enrollment = serializers.PrimaryKeyRelatedField(queryset=Enrollment.objects.all())
    enrollment_details = serializers.CharField(source='enrollment.__str__', read_only=True)
    subject = serializers.PrimaryKeyRelatedField(queryset=Subject.objects.all())
    subject_name = serializers.CharField(source='subject.name', read_only=True)

    class Meta:
        model = Result
        fields = ['id', 'enrollment', 'enrollment_details', 'subject', 'subject_name', 
                 'marks', 'grade', 'status', 'published_at', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']