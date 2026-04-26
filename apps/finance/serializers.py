from rest_framework import serializers
from .models import Invoice, Payment
from apps.students.models import Enrollment
from apps.users.models import User


class InvoiceSerializer(serializers.ModelSerializer):
    enrollment = serializers.PrimaryKeyRelatedField(queryset=Enrollment.objects.all())
    enrollment_details = serializers.CharField(source='enrollment.__str__', read_only=True)

    class Meta:
        model = Invoice
        fields = ['id', 'enrollment', 'enrollment_details', 'semester_index', 
                 'category', 'amount_due', 'amount_paid', 'status', 'due_date', 
                 'created_at', 'updated_at']
        read_only_fields = ['id', 'amount_paid', 'status', 'created_at', 'updated_at']


class PaymentSerializer(serializers.ModelSerializer):
    invoice = serializers.PrimaryKeyRelatedField(queryset=Invoice.objects.all())
    invoice_details = serializers.CharField(source='invoice.__str__', read_only=True)
    processed_by = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    processed_by_name = serializers.CharField(source='processed_by.get_full_name', read_only=True)

    class Meta:
        model = Payment
        fields = ['id', 'invoice', 'invoice_details', 'amount', 'method', 
                 'reference_number', 'processed_by', 'processed_by_name', 'created_at']
        read_only_fields = ['id', 'created_at']