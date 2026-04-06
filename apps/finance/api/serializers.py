from rest_framework import serializers

from apps.finance.models import FinancialRecord
from apps.finance.services import create_financial_record, update_financial_record


class FinancialRecordSerializer(serializers.ModelSerializer):
    created_by_email = serializers.EmailField(source="created_by.email", read_only=True)
    updated_by_email = serializers.EmailField(source="updated_by.email", read_only=True)

    class Meta:
        model = FinancialRecord
        fields = (
            "id",
            "amount",
            "record_type",
            "category",
            "transaction_date",
            "description",
            "created_at",
            "updated_at",
            "created_by_email",
            "updated_by_email",
        )
        read_only_fields = ("id", "created_at", "updated_at", "created_by_email", "updated_by_email")

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value

    def validate_category(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("Category must be at least 2 characters long.")
        return value

    def validate_description(self, value):
        return value.strip()

    def validate(self, attrs):
        transaction_date = attrs.get("transaction_date")
        if transaction_date and transaction_date.year < 2000:
            raise serializers.ValidationError({"transaction_date": "Transaction date must be year 2000 or later."})
        return attrs

    def create(self, validated_data):
        return create_financial_record(validated_data=validated_data, actor=self.context["request"].user)

    def update(self, instance, validated_data):
        return update_financial_record(instance=instance, validated_data=validated_data, actor=self.context["request"].user)
