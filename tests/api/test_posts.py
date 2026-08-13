import pytest
import requests
from jsonschema import validate

BASE_URL = "https://jsonplaceholder.typicode.com"

# ── Schemas ──────────────────────────────────────────
post_schema = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "number"},
        "id":     {"type": "number"},
        "title":  {"type": "string"},
        "body":   {"type": "string"}
    }
}

# ── Fixtures ──────────────────────────────────────────
@pytest.fixture
def base_url():
    return BASE_URL


# ── Tests ─────────────────────────────────────────────

def test_get_all_posts(base_url):
    response = requests.get(f"{base_url}/posts")

    assert response.status_code == 200
    assert len(response.json()) == 100


def test_get_single_post(base_url):
    response = requests.get(f"{base_url}/posts/1")
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    assert data["userId"] == 1
    assert "title" in data
    assert "body" in data
    validate(instance=data, schema=post_schema)


def test_create_post(base_url):
    new_post = {
        "title": "QA Automation Test",
        "body": "This post was created by pytest",
        "userId": 1
    }

    response = requests.post(f"{base_url}/posts", json=new_post)
    data = response.json()

    assert response.status_code == 201
    assert data["title"] == "QA Automation Test"
    assert data["userId"] == 1
    assert "id" in data


def test_delete_post(base_url):
    response = requests.delete(f"{base_url}/posts/1")

    assert response.status_code == 200


def test_get_invalid_post(base_url):
    response = requests.get(f"{base_url}/posts/99999")

    assert response.status_code == 404


@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_multiple_posts_schema(base_url, post_id):
    response = requests.get(f"{base_url}/posts/{post_id}")
    data = response.json()

    assert response.status_code == 200
    validate(instance=data, schema=post_schema)


def test_see_the_response(base_url):
    response = requests.get(f"{base_url}/posts/1")
    data = response.json()
    
    print("\n")
    print("=== WHAT THE API RETURNED ===")
    print("Status Code :", response.status_code)
    print("userId      :", data["userId"])
    print("id          :", data["id"])
    print("title       :", data["title"])
    print("body        :", data["body"][:50], "...")
    print("=== END OF RESPONSE ===")
    
    assert response.status_code == 200