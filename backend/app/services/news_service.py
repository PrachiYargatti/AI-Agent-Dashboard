import requests

from app import config
from app.services.errors import ServiceError

URL = "https://newsapi.org/v2/top-headlines"


def get_tech_news(limit: int = 5) -> list:
    if not config.NEWS_API_KEY:
        raise ServiceError("News service is not configured.", 503)

    try:
        response = requests.get(
            URL,
            params={
                "category": "technology",
                "language": "en",
                "pageSize": limit,
                "apiKey": config.NEWS_API_KEY,
            },
            timeout=config.REQUEST_TIMEOUT,
        )
    except requests.RequestException:
        raise ServiceError("News service is unreachable.", 502)

    if response.status_code != 200:
        raise ServiceError("News service returned an error.", 502)

    news = []
    for article in response.json().get("articles", []):
        title = article.get("title")
        if not title or title == "[Removed]":
            continue
        news.append(
            {
                "title": title,
                "source": (article.get("source") or {}).get("name"),
                "url": article.get("url"),
            }
        )

    return news
