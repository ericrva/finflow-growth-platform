
import pytest

from app.core.auth import create_access_token


@pytest.fixture
def test_user(client):
    response = client.post(
        "/users",
        json={
            "email": "auth_test@finflow.com",
            "full_name": "Authentication Test",
            "password": "TestPassword123",
        },
    )

    assert response.status_code == 201
    return response.json()


@pytest.fixture
def auth_headers(client, test_user):
    response = client.post(
        "/auth/login",
        data={
            "username": "auth_test@finflow.com",
            "password": "TestPassword123",
        },
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def test_login_success(client, test_user):
    response = client.post(
        "/auth/login",
        data={
            "username": "auth_test@finflow.com",
            "password": "TestPassword123",
        },
    )

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert "access_token" in response.json()


def test_login_invalid_password(client, test_user):
    response = client.post(
        "/auth/login",
        data={
            "username": "auth_test@finflow.com",
            "password": "WrongPassword123",
        },
    )

    assert response.status_code == 401


def test_login_nonexistent_user(client):
    response = client.post(
        "/auth/login",
        data={
            "username": "unknown@finflow.com",
            "password": "TestPassword123",
        },
    )

    assert response.status_code == 401


def test_list_users_without_token(client, test_user):
    response = client.get("/users/")

    assert response.status_code == 401


def test_list_users_with_token(client, auth_headers, test_user):
    response = client.get("/users/", headers=auth_headers)

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_own_profile(client, auth_headers, test_user):
    response = client.get("/users/me", headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["email"] == "auth_test@finflow.com"


def test_get_other_user_forbidden(client, auth_headers, test_user):
    response = client.get("/users/2", headers=auth_headers)

    assert response.status_code == 403


def test_invalid_token(client, test_user):
    response = client.get(
        "/users/",
        headers={"Authorization": "Bearer invalid.token.value"},
    )

    assert response.status_code == 401
