from django.test import TestCase
from rest_framework.test import APIClient

from apps.users.models import User


class AuthenticationApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email="admin@test.com",
            password="Admin@12345",
            first_name="Admin",
            last_name="User",
            role=User.Role.ADMIN,
            status=User.Status.ACTIVE,
            is_staff=True,
        )

    def test_login_returns_tokens_and_user_payload(self):
        response = self.client.post(
            "/api/auth/login/",
            {"email": "admin@test.com", "password": "Admin@12345"},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.json())
        self.assertEqual(response.json()["user"]["role"], User.Role.ADMIN)
