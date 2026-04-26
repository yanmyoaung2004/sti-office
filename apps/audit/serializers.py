from rest_framework import serializers
from .models import AuditLog
from apps.users.models import User


class AuditLogSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = AuditLog
        fields = ['id', 'user', 'username', 'action', 'model_name', 'object_id', 
                 'object_repr', 'changes', 'timestamp', 'ip_address', 'user_agent']
        read_only_fields = ['id', 'timestamp']