from django.test import TestCase
from rest_framework.test import APIClient

from apps.users.models import User


class UserApiTests(TestCase):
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
        self.viewer = User.objects.create_user(
            email="viewer@test.com",
            password="Viewer@12345",
            first_name="Viewer",
            last_name="User",
            role=User.Role.VIEWER,
            status=User.Status.ACTIVE,
        )

    def authenticate(self, user):
        self.client.force_authenticate(user=user)

    def test_admin_can_create_user(self):
        self.authenticate(self.admin)
        payload = {
            "email": "analyst@test.com",
            "first_name": "Analyst",
            "last_name": "User",
            "password": "Analyst@12345",
            "role": User.Role.ANALYST,
            "status": User.Status.ACTIVE,
        }

        response = self.client.post("/api/users/", payload, format="json")

        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(email="analyst@test.com").exists())

    def test_viewer_cannot_list_users(self):
        self.authenticate(self.viewer)

        response = self.client.get("/api/users/")

        self.assertEqual(response.status_code, 403)

    def test_authenticated_user_can_fetch_current_profile(self):
        self.authenticate(self.viewer)

        response = self.client.get("/api/users/me/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["email"], "viewer@test.com")
