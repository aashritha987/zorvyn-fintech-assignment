import django_filters

from apps.finance.models import FinancialRecord


class FinancialRecordFilter(django_filters.FilterSet):
    start_date = django_filters.DateFilter(field_name="transaction_date", lookup_expr="gte")
    end_date = django_filters.DateFilter(field_name="transaction_date", lookup_expr="lte")

    class Meta:
        model = FinancialRecord
        fields = ("record_type", "category", "start_date", "end_date")
