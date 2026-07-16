"""
Tests for GET /users/{username}
"""
import jsonschema
import pytest
from utils.schemas import USER_SCHEMA


def test_get_user_returns_200(api_client, known_user):
    response = api_client.get_user(known_user)
    assert response.status_code == 200


def test_get_user_response_matches_schema(api_client, known_user):
    response = api_client.get_user(known_user)
    jsonschema.validate(instance=response.json(), schema=USER_SCHEMA)


def test_get_user_returns_correct_login(api_client, known_user):
    response = api_client.get_user(known_user)
    body = response.json()
    assert body["login"].lower() == known_user.lower()


def test_get_user_public_repos_is_non_negative(api_client, known_user):
    response = api_client.get_user(known_user)
    body = response.json()
    assert body["public_repos"] >= 0


def test_get_nonexistent_user_returns_404(api_client):
    response = api_client.get_user("this-username-should-not-exist-zzz-99999")
    assert response.status_code == 404


def test_get_user_response_headers_include_json_content_type(api_client, known_user):
    response = api_client.get_user(known_user)
    assert "application/json" in response.headers["Content-Type"]


@pytest.mark.parametrize("username", ["octocat", "torvalds", "gvanrossum"])
def test_get_user_for_several_known_accounts(api_client, username):
    response = api_client.get_user(username)
    assert response.status_code == 200
    assert response.json()["login"].lower() == username.lower()
