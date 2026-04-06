from apps.finance.models import FinancialRecord


def get_financial_record_queryset():
    return (
        FinancialRecord.objects.select_related("created_by", "updated_by")
        .filter(is_deleted=False)
        .order_by("-transaction_date", "-created_at")
    )
