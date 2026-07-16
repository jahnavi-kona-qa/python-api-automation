"""
Tests for repository-related endpoints:
GET /users/{username}/repos
GET /repos/{owner}/{repo}
"""
import jsonschema
from utils.schemas import REPO_LIST_SCHEMA, REPO_SCHEMA


def test_get_user_repos_returns_200(api_client, known_user):
    response = api_client.get_user_repos(known_user)
    assert response.status_code == 200


def test_get_user_repos_response_matches_schema(api_client, known_user):
    response = api_client.get_user_repos(known_user)
    jsonschema.validate(instance=response.json(), schema=REPO_LIST_SCHEMA)


def test_get_user_repos_respects_per_page_param(api_client, known_user):
    response = api_client.get_user_repos(known_user, per_page=2)
    body = response.json()
    assert len(body) <= 2


def test_get_specific_repo_returns_200(api_client):
    response = api_client.get_repo("octocat", "Hello-World")
    assert response.status_code == 200


def test_get_specific_repo_matches_schema(api_client):
    response = api_client.get_repo("octocat", "Hello-World")
    jsonschema.validate(instance=response.json(), schema=REPO_SCHEMA)


def test_get_specific_repo_full_name_matches_owner_and_name(api_client):
    response = api_client.get_repo("octocat", "Hello-World")
    body = response.json()
    assert body["full_name"] == "octocat/Hello-World"


def test_get_nonexistent_repo_returns_404(api_client):
    response = api_client.get_repo("octocat", "this-repo-does-not-exist-zzz")
    assert response.status_code == 404
