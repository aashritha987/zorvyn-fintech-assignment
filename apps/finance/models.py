from decimal import Decimal

from django.db import models

from apps.common.models import AuditModel


class FinancialRecord(AuditModel):
    class RecordType(models.TextChoices):
        INCOME = "INCOME", "Income"
        EXPENSE = "EXPENSE", "Expense"

    amount = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    record_type = models.CharField(max_length=20, choices=RecordType.choices)
    category = models.CharField(max_length=100)
    transaction_date = models.DateField()
    description = models.TextField(blank=True)
    is_deleted = models.BooleanField(default=False)

    class Meta:
        ordering = ["-transaction_date", "-created_at"]
        indexes = [
            models.Index(fields=["record_type"]),
            models.Index(fields=["category"]),
            models.Index(fields=["transaction_date"]),
            models.Index(fields=["is_deleted"]),
        ]

    def __str__(self):
        return f"{self.record_type} - {self.amount} - {self.category}"
