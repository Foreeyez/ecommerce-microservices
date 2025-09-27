import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()


@pytest.mark.django_db
class TestAuthFlow:

    def setup_method(self):
        self.client = APIClient()

    def test_register_user(self):
        data = {
            "username": "johndoe",
            "email": "john@example.com",
            "password": "strongpassword123"
        }
        response = self.client.post("/auth/register/", data, format="json")
        assert response.status_code == 201
        assert User.objects.filter(email="john@example.com").exists()

    def test_login_returns_tokens(self):
        user = User.objects.create_user(
            username="janedoe",
            email="jane@example.com",
            password="testpass123"
        )
        data = {"email": "jane@example.com", "password": "testpass123"}
        response = self.client.post("/auth/login/", data, format="json")
        assert response.status_code == 200
        assert "access" in response.data
        assert "refresh" in response.data

    def test_profile_requires_auth(self):
        response = self.client.get("/auth/profile/")
        assert response.status_code == 401  # Unauthorized

    def test_profile_with_token(self):
        user = User.objects.create_user(
            username="mark",
            email="mark@example.com",
            password="password456"
        )
        login_data = {"email": "mark@example.com", "password": "password456"}
        login_response = self.client.post("/auth/login/", login_data, format="json")
        token = login_response.data["access"]

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        profile_response = self.client.get("/auth/profile/")
        assert profile_response.status_code == 200
        assert profile_response.data["email"] == "mark@example.com"
