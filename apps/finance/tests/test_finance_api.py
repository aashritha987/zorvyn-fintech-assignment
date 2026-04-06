from datetime import date
from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APIClient

from apps.finance.models import FinancialRecord
from apps.users.models import User


class FinancialRecordApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.admin = User.objects.create_user(
            email="admin@test.com",
            password="Admin@12345",
            first_name="Admin",
            last_name="User",
            role=User.Role.ADMIN,
            status=User.Status.ACTIVE,
            is_staff=True,
        )
        self.analyst = User.objects.create_user(
            email="analyst@test.com",
            password="Analyst@12345",
            first_name="Analyst",
            last_name="User",
            role=User.Role.ANALYST,
            status=User.Status.ACTIVE,
        )
        self.record = FinancialRecord.objects.create(
            amount=Decimal("1250.00"),
            record_type=FinancialRecord.RecordType.INCOME,
            category="Consulting",
            transaction_date=date(2026, 3, 10),
            description="Consulting retainer",
            created_by=self.admin,
            updated_by=self.admin,
        )

    def authenticate(self, user):
        self.client.force_authenticate(user=user)

    def test_admin_can_create_financial_record(self):
        self.authenticate(self.admin)
        payload = {
            "amount": "950.50",
            "record_type": FinancialRecord.RecordType.EXPENSE,
            "category": "Software",
            "transaction_date": "2026-03-15",
            "description": "SaaS tools",
        }

        response = self.client.post("/api/records/", payload, format="json")

        self.assertEqual(response.status_code, 201)
        self.assertEqual(FinancialRecord.objects.filter(is_deleted=False).count(), 2)

    def test_analyst_cannot_create_financial_record(self):
        self.authenticate(self.analyst)
        payload = {
            "amount": "950.50",
            "record_type": FinancialRecord.RecordType.EXPENSE,
            "category": "Software",
            "transaction_date": "2026-03-15",
            "description": "SaaS tools",
        }

        response = self.client.post("/api/records/", payload, format="json")

        self.assertEqual(response.status_code, 403)

    def test_record_listing_supports_filtering(self):
        self.authenticate(self.admin)

        response = self.client.get("/api/records/?record_type=INCOME&category=Consulting")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["count"], 1)

    def test_delete_is_soft_delete(self):
        self.authenticate(self.admin)

        response = self.client.delete(f"/api/records/{self.record.id}/")

        self.assertEqual(response.status_code, 204)
        self.record.refresh_from_db()
        self.assertTrue(self.record.is_deleted)
