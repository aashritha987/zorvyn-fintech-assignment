from apps.finance.models import FinancialRecord


def create_financial_record(*, validated_data, actor):
    return FinancialRecord.objects.create(created_by=actor, updated_by=actor, **validated_data)


def update_financial_record(*, instance, validated_data, actor):
    for field, value in validated_data.items():
        setattr(instance, field, value)
    instance.updated_by = actor
    instance.save()
    return instance


def soft_delete_financial_record(*, instance, actor):
    instance.is_deleted = True
    instance.updated_by = actor
    instance.save(update_fields=["is_deleted", "updated_by", "updated_at"])
    return instance
