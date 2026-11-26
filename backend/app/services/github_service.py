import re

import requests

from app import config
from app.services.errors import ServiceError

# GitHub usernames: letters, digits and single hyphens, up to 39 characters.
USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")


def get_recent_activity(username: str, limit: int = 5) -> list:
    username = username.strip().strip("'\"")

    if not USERNAME_PATTERN.match(username):
        raise ServiceError("Invalid GitHub username.", 400)

    headers = {"Accept": "application/vnd.github+json"}
    if config.GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {config.GITHUB_TOKEN}"

    try:
        response = requests.get(
            f"https://api.github.com/users/{username}/events/public",
            headers=headers,
            timeout=config.REQUEST_TIMEOUT,
        )
    except requests.RequestException:
        raise ServiceError("GitHub is unreachable.", 502)

    if response.status_code == 404:
        raise ServiceError(f"GitHub user '{username}' not found.", 404)
    if response.status_code in (403, 429):
        raise ServiceError("GitHub rate limit reached. Try again later.", 429)
    if response.status_code != 200:
        raise ServiceError("GitHub returned an error.", 502)

    return [
        {
            "type": event.get("type"),
            "repo": (event.get("repo") or {}).get("name"),
            "created_at": event.get("created_at"),
        }
        for event in response.json()[:limit]
    ]
