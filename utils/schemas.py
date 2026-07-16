"""
JSON Schemas used to validate API response structure.
Validating structure (not just status codes) catches breaking changes
in the API contract that a simple `assert response.status_code == 200`
would miss entirely.
"""

USER_SCHEMA = {
    "type": "object",
    "required": ["login", "id", "type", "html_url", "public_repos"],
    "properties": {
        "login": {"type": "string"},
        "id": {"type": "integer"},
        "type": {"type": "string"},
        "html_url": {"type": "string"},
        "public_repos": {"type": "integer"},
        "followers": {"type": "integer"},
        "following": {"type": "integer"},
    },
}

REPO_SCHEMA = {
    "type": "object",
    "required": ["id", "name", "full_name", "owner", "html_url"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "full_name": {"type": "string"},
        "html_url": {"type": "string"},
        "owner": {"type": "object"},
        "private": {"type": "boolean"},
        "fork": {"type": "boolean"},
    },
}

REPO_LIST_SCHEMA = {
    "type": "array",
    "items": REPO_SCHEMA,
}

SEARCH_RESULT_SCHEMA = {
    "type": "object",
    "required": ["total_count", "items"],
    "properties": {
        "total_count": {"type": "integer"},
        "incomplete_results": {"type": "boolean"},
        "items": {"type": "array"},
    },
}
