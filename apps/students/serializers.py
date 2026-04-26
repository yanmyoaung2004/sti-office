from rest_framework import serializers
from .models import Student, Enrollment, EnrollmentSOPChecklist, StatusHistory
from apps.users.models import User
from apps.intake.models import Intake


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'full_name', 'nrc', 'email', 'phone', 'parent_name', 
                 'parent_phone', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class EnrollmentSerializer(serializers.ModelSerializer):
    student = serializers.PrimaryKeyRelatedField(queryset=Student.objects.all())
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    intake = serializers.PrimaryKeyRelatedField(queryset=Intake.objects.all())
    intake_code = serializers.CharField(source='intake.code', read_only=True)
    sop_checklist = serializers.SerializerMethodField()

    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'student_name', 'intake', 'intake_code', 
                 'current_semester', 'status', 'sop_checklist', 
                 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_sop_checklist(self, obj):
        if hasattr(obj, 'sopchecklist'):
            return EnrollmentSOPChecklistSerializer(obj.sopchecklist).data
        return None


class EnrollmentSOPChecklistSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnrollmentSOPChecklist
        fields = ['id', 'contract_signed', 'id_card_issued', 
                 'parent_present', 'student_present']


class StatusHistorySerializer(serializers.ModelSerializer):
    enrollment = serializers.PrimaryKeyRelatedField(queryset=Enrollment.objects.all())
    changed_by = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    changed_by_name = serializers.CharField(source='changed_by.get_full_name', read_only=True)

    class Meta:
        model = StatusHistory
        fields = ['id', 'enrollment', 'old_status', 'new_status', 
                 'reason_code', 'comments', 'changed_by', 'changed_by_name', 
                 'created_at']
        read_only_fields = ['id', 'created_at']