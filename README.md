# Python API Test Automation

REST API test automation suite built with **Python** and **pytest**, testing the public [GitHub REST API](https://docs.github.com/en/rest). Built as a hands-on project to apply Python to real API testing work — status code checks, JSON schema validation, and parametrized test cases.

## Overview

This suite tests three GitHub API endpoint groups:
- `GET /users/{username}` — user profile data
- `GET /users/{username}/repos` and `GET /repos/{owner}/{repo}` — repository data
- `GET /search/repositories` — search results

## Tech Stack

- Python 3.12
- pytest
- requests
- jsonschema (response schema validation)
- pytest-html (HTML reports)
- GitHub Actions (CI, including a weekly scheduled run)

## Project Structure

```
tests/
  conftest.py         # Shared fixtures (API client, test data)
  test_users.py        # /users endpoint tests
  test_repos.py         # /repos endpoint tests
  test_search.py         # /search/repositories tests
utils/
  api_client.py          # Thin requests wrapper for the GitHub API
  schemas.py               # JSON Schemas for response validation
.github/workflows/
  api-tests.yml               # CI pipeline
pytest.ini
requirements.txt
```

## What's Covered

- Status code assertions (200, 404)
- **JSON schema validation** — not just "did it return something," but "does the response match the expected shape"
- Parametrized tests across multiple usernames
- Response header checks (Content-Type)
- Query parameter behavior (`per_page`)
- Basic relevance checks on search results

## Getting Started

```bash
git clone https://github.com/jahnavi-kona-qa/python-api-automation.git
cd python-api-automation
pip install -r requirements.txt
pytest
```

Generate an HTML report:

```bash
pytest --html=report.html --self-contained-html
```

Run a single test file:

```bash
pytest tests/test_users.py -v
```

## A Real Lesson From Building This

While building and testing this suite, several of my test runs against the live GitHub API returned **403 Forbidden** instead of the expected response, because of GitHub's unauthenticated rate limit (60 requests/hour per IP). Rather than treat that as a bug, it was a useful reminder that **real APIs have real constraints** — rate limits, auth requirements, eventual consistency — that a test suite has to account for, not just the happy path. A more production-ready version of this suite would authenticate requests (raising the limit to 5,000/hour) and add retry/backoff handling for 403/429 responses.

## What I Learned Building This

- How to structure a Python test suite with **pytest fixtures** (`conftest.py`) so a shared API client and test data don't get redefined in every file.
- Using **JSON Schema validation** (`jsonschema` library) to check response *structure*, which catches contract-breaking changes that a plain status-code check would miss.
- Writing a small **API client wrapper class** instead of calling `requests.get()` directly in tests, so the base URL, headers, and timeout live in one place.
- Using `@pytest.mark.parametrize` to run the same test logic against multiple inputs without duplicating test functions.
- Real API behavior under rate limiting, and why production test suites need authentication and retry handling, not just clean-path assumptions.
- Setting up a **GitHub Actions** workflow with a scheduled weekly run, to catch cases where an external API changes shape even without a code change on my side.

## Future Improvements

- Add authenticated requests to avoid rate limiting in CI
- Add retry/backoff logic for 403/429 responses
- Add POST/PATCH tests against a sandboxed, writable API
- Add response time / performance assertions
- Docker containerization

## About

Python + pytest REST API test automation suite for the GitHub API, demonstrating schema validation, fixtures, parametrization, and CI integration.
