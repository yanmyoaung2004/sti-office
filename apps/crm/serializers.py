from rest_framework import serializers
from .models import Enquiry
from apps.academics.models import Major


class EnquirySerializer(serializers.ModelSerializer):
    interested_major = serializers.PrimaryKeyRelatedField(queryset=Major.objects.all())
    interested_major_name = serializers.CharField(source='interested_major.name', read_only=True)

    class Meta:
        model = Enquiry
        fields = ['id', 'name', 'phone', 'email', 'interested_major', 'interested_major_name', 
                 'status', 'follow_up_date', 'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']