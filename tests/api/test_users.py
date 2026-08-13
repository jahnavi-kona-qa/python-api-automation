import pytest
import requests
from jsonschema import validate

BASE_URL = "https://jsonplaceholder.typicode.com"

user_schema = {
    "type": "object",
    "required": ["id", "name", "username", "email"],
    "properties": {
        "id":       {"type": "number"},
        "name":     {"type": "string"},
        "username": {"type": "string"},
        "email":    {"type": "string"}
    }
}

@pytest.fixture
def base_url():
    return BASE_URL


def test_get_all_users(base_url):
    response = requests.get(f"{base_url}/users")

    assert response.status_code == 200
    assert len(response.json()) == 10


def test_get_single_user(base_url):
    response = requests.get(f"{base_url}/users/1")
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    assert "name" in data
    assert "email" in data
    validate(instance=data, schema=user_schema)


def test_get_invalid_user(base_url):
    response = requests.get(f"{base_url}/users/99999")

    assert response.status_code == 404


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_multiple_users_schema(base_url, user_id):
    response = requests.get(f"{base_url}/users/{user_id}")
    data = response.json()

    assert response.status_code == 200
    validate(instance=data, schema=user_schema)