from datetime import date, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand

from apps.finance.models import FinancialRecord
from apps.users.models import User


class Command(BaseCommand):
    help = "Seed demo users and finance records for local evaluation."

    def handle(self, *args, **options):
        admin_user, _ = User.objects.get_or_create(
            email="admin@example.com",
            defaults={
                "first_name": "Admin",
                "last_name": "User",
                "role": User.Role.ADMIN,
                "status": User.Status.ACTIVE,
                "is_staff": True,
            },
        )
        admin_user.set_password("Admin@12345")
        admin_user.save()

        analyst_user, _ = User.objects.get_or_create(
            email="analyst@example.com",
            defaults={
                "first_name": "Analyst",
                "last_name": "User",
                "role": User.Role.ANALYST,
                "status": User.Status.ACTIVE,
            },
        )
        analyst_user.set_password("Analyst@12345")
        analyst_user.save()

        viewer_user, _ = User.objects.get_or_create(
            email="viewer@example.com",
            defaults={
                "first_name": "Viewer",
                "last_name": "User",
                "role": User.Role.VIEWER,
                "status": User.Status.ACTIVE,
            },
        )
        viewer_user.set_password("Viewer@12345")
        viewer_user.save()

        sample_records = [
            {
                "amount": Decimal("125000.00"),
                "record_type": FinancialRecord.RecordType.INCOME,
                "category": "Consulting",
                "transaction_date": date.today() - timedelta(days=25),
                "description": "Monthly consulting retainer",
            },
            {
                "amount": Decimal("34000.00"),
                "record_type": FinancialRecord.RecordType.EXPENSE,
                "category": "Operations",
                "transaction_date": date.today() - timedelta(days=18),
                "description": "Vendor and cloud bills",
            },
            {
                "amount": Decimal("18500.00"),
                "record_type": FinancialRecord.RecordType.EXPENSE,
                "category": "Payroll",
                "transaction_date": date.today() - timedelta(days=12),
                "description": "Contractor payout",
            },
            {
                "amount": Decimal("88000.00"),
                "record_type": FinancialRecord.RecordType.INCOME,
                "category": "Subscriptions",
                "transaction_date": date.today() - timedelta(days=7),
                "description": "Annual subscription revenue",
            },
        ]

        for record in sample_records:
            FinancialRecord.objects.get_or_create(
                category=record["category"],
                amount=record["amount"],
                transaction_date=record["transaction_date"],
                defaults={
                    **record,
                    "created_by": admin_user,
                    "updated_by": admin_user,
                },
            )

        self.stdout.write(self.style.SUCCESS("Demo users and financial records seeded successfully."))
