import pytest

from app.core.security import get_password_hash
from app.db.models.user import User


def test_create_user(client, setup_database):
    response = client.post(
        "/api/v1/users/",
        json={"email": "test@example.com", "password": "testpassword"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data


def test_create_user_duplicate_email(client, setup_database):
    client.post(
        "/api/v1/users/",
        json={"email": "duplicate@example.com", "password": "testpassword"}
    )
    response = client.post(
        "/api/v1/users/",
        json={"email": "duplicate@example.com", "password": "testpassword"}
    )
    assert response.status_code == 400


def test_login(client, setup_database):
    client.post(
        "/api/v1/users/",
        json={"email": "login@example.com", "password": "testpassword"}
    )
    response = client.post(
        "/api/v1/auth/token",
        data={"username": "login@example.com", "password": "testpassword"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"