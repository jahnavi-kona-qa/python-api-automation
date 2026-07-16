"""
Tests for GET /search/repositories
"""
import jsonschema
from utils.schemas import SEARCH_RESULT_SCHEMA


def test_search_repositories_returns_200(api_client):
    response = api_client.search_repositories("playwright")
    assert response.status_code == 200


def test_search_repositories_matches_schema(api_client):
    response = api_client.search_repositories("playwright")
    jsonschema.validate(instance=response.json(), schema=SEARCH_RESULT_SCHEMA)


def test_search_repositories_returns_results_for_common_term(api_client):
    response = api_client.search_repositories("playwright")
    body = response.json()
    assert body["total_count"] > 0
    assert len(body["items"]) > 0


def test_search_repositories_items_contain_expected_term(api_client):
    response = api_client.search_repositories("playwright")
    body = response.json()
    # At least one of the top results should reference the search term
    # in its name or description -- a basic relevance sanity check.
    matches = [
        item for item in body["items"]
        if "playwright" in (item.get("name") or "").lower()
        or "playwright" in (item.get("description") or "").lower()
    ]
    assert len(matches) > 0
