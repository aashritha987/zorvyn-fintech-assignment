from datetime import date
from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APIClient

from apps.finance.models import FinancialRecord
from apps.users.models import User


class DashboardApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.viewer = User.objects.create_user(
            email="viewer@test.com",
            password="Viewer@12345",
            first_name="Viewer",
            last_name="User",
            role=User.Role.VIEWER,
            status=User.Status.ACTIVE,
        )
        FinancialRecord.objects.bulk_create(
            [
                FinancialRecord(
                    amount=Decimal("1000.00"),
                    record_type=FinancialRecord.RecordType.INCOME,
                    category="Consulting",
                    transaction_date=date(2026, 1, 10),
                    created_by=self.viewer,
                    updated_by=self.viewer,
                ),
                FinancialRecord(
                    amount=Decimal("300.00"),
                    record_type=FinancialRecord.RecordType.EXPENSE,
                    category="Operations",
                    transaction_date=date(2026, 1, 18),
                    created_by=self.viewer,
                    updated_by=self.viewer,
                ),
                FinancialRecord(
                    amount=Decimal("500.00"),
                    record_type=FinancialRecord.RecordType.INCOME,
                    category="Subscriptions",
                    transaction_date=date(2026, 2, 5),
                    created_by=self.viewer,
                    updated_by=self.viewer,
                ),
            ]
        )

    def authenticate(self, user):
        self.client.force_authenticate(user=user)

    def test_dashboard_summary_returns_expected_totals(self):
        self.authenticate(self.viewer)

        response = self.client.get("/api/dashboard/summary/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["record_count"], 3)
        self.assertEqual(response.json()["net_balance"], 1200.0)

    def test_dashboard_summary_supports_date_range(self):
        self.authenticate(self.viewer)

        response = self.client.get("/api/dashboard/summary/?start_date=2026-02-01&end_date=2026-02-28")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["record_count"], 1)
