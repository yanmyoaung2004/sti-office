from rest_framework import serializers
from .models import Staff, Training
from apps.users.models import User, Department


class StaffSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    department = serializers.PrimaryKeyRelatedField(queryset=Department.objects.all())
    department_name = serializers.CharField(source='department.name', read_only=True)

    class Meta:
        model = Staff
        fields = ['id', 'user', 'user_name', 'employee_id', 'department', 
                 'department_name', 'position', 'hire_date', 'is_active']


class TrainingSerializer(serializers.ModelSerializer):
    staff = serializers.PrimaryKeyRelatedField(queryset=Staff.objects.all())
    staff_name = serializers.CharField(source='staff.user.get_full_name', read_only=True)

    class Meta:
        model = Training
        fields = ['id', 'staff', 'staff_name', 'title', 'description', 
                 'start_date', 'end_date', 'completed', 'created_at']