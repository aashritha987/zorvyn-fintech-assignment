from django.contrib import admin

from apps.finance.models import FinancialRecord


@admin.register(FinancialRecord)
class FinancialRecordAdmin(admin.ModelAdmin):
    list_display = ("id", "record_type", "amount", "category", "transaction_date", "is_deleted")
    list_filter = ("record_type", "category", "is_deleted")
    search_fields = ("category", "description")
