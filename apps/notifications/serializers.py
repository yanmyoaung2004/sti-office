from rest_framework import serializers
from .models import Notification
from apps.users.models import User


class NotificationSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)

    class Meta:
        model = Notification
        fields = ['id', 'user', 'user_name', 'title', 'message', 'is_read', 'created_at']
        read_only_fields = ['id', 'created_at']