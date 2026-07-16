"""
Thin wrapper around the `requests` library for the GitHub REST API.

Keeping API calls behind a small client class (rather than calling
`requests.get()` directly inside every test) means the base URL, headers,
and timeout are defined once and reused everywhere -- the same pattern
used in most real-world API test frameworks.
"""
import requests

BASE_URL = "https://api.github.com"
DEFAULT_TIMEOUT = 10


class GitHubApiClient:
    def __init__(self, base_url: str = BASE_URL, timeout: int = DEFAULT_TIMEOUT):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/vnd.github+json"})

    def get_user(self, username: str) -> requests.Response:
        return self.session.get(f"{self.base_url}/users/{username}", timeout=self.timeout)

    def get_user_repos(self, username: str, per_page: int = 10) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/users/{username}/repos",
            params={"per_page": per_page},
            timeout=self.timeout,
        )

    def get_repo(self, owner: str, repo: str) -> requests.Response:
        return self.session.get(f"{self.base_url}/repos/{owner}/{repo}", timeout=self.timeout)

    def search_repositories(self, query: str) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/search/repositories",
            params={"q": query},
            timeout=self.timeout,
        )

    def get_rate_limit(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/rate_limit", timeout=self.timeout)
