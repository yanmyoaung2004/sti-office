from rest_framework import serializers
from .models import Major, Subject


class MajorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Major
        fields = ['id', 'name', 'code', 'total_semesters', 'duration_months']


class SubjectSerializer(serializers.ModelSerializer):
    major = serializers.PrimaryKeyRelatedField(queryset=Major.objects.all())
    major_name = serializers.CharField(source='major.name', read_only=True)

    class Meta:
        model = Subject
        fields = ['id', 'major', 'major_name', 'name', 'code', 'semester_index', 'credit_hours']