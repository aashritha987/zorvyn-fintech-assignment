from django.db.models import Case, Count, DecimalField, F, Sum, Value, When
from django.db.models.functions import TruncMonth

from apps.finance.models import FinancialRecord


def build_dashboard_summary(*, start_date=None, end_date=None):
    queryset = FinancialRecord.objects.filter(is_deleted=False)
    if start_date:
        queryset = queryset.filter(transaction_date__gte=start_date)
    if end_date:
        queryset = queryset.filter(transaction_date__lte=end_date)

    totals = queryset.aggregate(
        total_income=Sum(
            Case(
                When(record_type=FinancialRecord.RecordType.INCOME, then=F("amount")),
                default=Value(0),
                output_field=DecimalField(max_digits=12, decimal_places=2),
            )
        ),
        total_expenses=Sum(
            Case(
                When(record_type=FinancialRecord.RecordType.EXPENSE, then=F("amount")),
                default=Value(0),
                output_field=DecimalField(max_digits=12, decimal_places=2),
            )
        ),
    )

    total_income = totals["total_income"] or 0
    total_expenses = totals["total_expenses"] or 0

    category_totals = list(
        queryset.values("category", "record_type")
        .annotate(total_amount=Sum("amount"), transaction_count=Count("id"))
        .order_by("-total_amount", "category", "record_type")
    )

    monthly_trends = list(
        queryset.annotate(month=TruncMonth("transaction_date"))
        .values("month", "record_type")
        .annotate(total_amount=Sum("amount"), transaction_count=Count("id"))
        .order_by("month", "record_type")
    )

    recent_activity = list(
        queryset.values("id", "record_type", "amount", "category", "transaction_date", "description")[:5]
    )

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "net_balance": total_income - total_expenses,
        "record_count": queryset.count(),
        "category_totals": category_totals,
        "monthly_trends": monthly_trends,
        "recent_activity": recent_activity,
    }
