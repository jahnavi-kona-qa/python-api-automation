"""
Shared pytest fixtures.
`conftest.py` is auto-discovered by pytest, so any fixture defined here
is available to every test file in this directory without an import.
"""
import pytest
from utils.api_client import GitHubApiClient


@pytest.fixture(scope="session")
def api_client():
    """One shared client/session for the whole test run."""
    return GitHubApiClient()


@pytest.fixture
def known_user():
    """A stable, well-known public account used across several tests."""
    return "octocat"
