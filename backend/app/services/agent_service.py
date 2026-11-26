"""Rule-based AI agent.

Queries about weather, tasks, news or GitHub are routed to the matching data
service. "Generate my day" combines several sources into one Gemini prompt.
Anything else is passed straight to Gemini as a general question.
"""

import re
from datetime import datetime

from app import config
from app.services import github_service, news_service, task_service, weather_service
from app.services.errors import ServiceError
from app.services.gemini_service import ask_gemini

BRIEFING_PHRASES = ("generate my day", "daily briefing", "my day")

# Captures the city in phrases like "weather in New York today".
CITY_PATTERN = re.compile(
    r"\b(?:in|for|at)\s+([^\W\d_][\w .'-]*?)\s*"
    r"(?:\b(?:today|now|tomorrow|tonight|please)\b|[?.!,]|$)",
    re.IGNORECASE,
)

NOT_A_CITY = {"today", "tomorrow", "tonight", "now", "me", "us", "the weekend", "this week"}


def extract_city(query: str) -> str:
    """Return the city mentioned in a weather query, or the default city."""
    match = CITY_PATTERN.search(query)

    if match:
        city = match.group(1).strip()
        if city.lower() not in NOT_A_CITY:
            return city

    return config.DEFAULT_CITY


def _weather_text(query: str) -> str:
    return weather_service.describe_weather(
        weather_service.get_current_weather(extract_city(query))
    )


def _news_text() -> str:
    headlines = [item["title"] for item in news_service.get_tech_news()]
    if not headlines:
        return "No headlines found."
    return "\n".join(f"{i}. {title}" for i, title in enumerate(headlines, start=1))


def _tasks_text() -> str:
    titles = [task["title"] for task in task_service.list_tasks() if task.get("title")]
    if not titles:
        return "No tasks found."
    return "\n".join(f"- {title}" for title in titles)


def _github_text() -> str:
    events = github_service.get_recent_activity(config.GITHUB_USERNAME)
    if not events:
        return "No recent public GitHub activity."
    return "\n".join(f"- {event['type']}: {event['repo']}" for event in events)


def _safe(section, *args) -> str:
    """Run one data source; a failing source must not break the whole briefing."""
    try:
        return section(*args)
    except ServiceError:
        return "Unavailable right now."


def generate_my_day() -> str:
    weather = _safe(_weather_text, config.DEFAULT_CITY)
    news = _safe(_news_text)
    tasks = _safe(_tasks_text)
    today = datetime.now().strftime("%A, %d %B %Y")

    prompt = f"""You are a productivity assistant. Today is {today}.

Weather:
{weather}

Top tech news:
{news}

My tasks:
{tasks}

Write a concise daily briefing (under 150 words) using only the information above.
If a section says it is unavailable, mention that briefly instead of inventing details.

Format:

Good morning.

Weather:
...

Top News:
...

Tasks:
...

Recommended Focus:
...
"""
    return ask_gemini(prompt)


def route_query(query: str) -> str:
    text = query.lower()

    if any(phrase in text for phrase in BRIEFING_PHRASES):
        return generate_my_day()
    if "weather" in text:
        return _weather_text(query)
    if "task" in text or "todo" in text or "to-do" in text:
        return _tasks_text()
    if "news" in text or "headline" in text:
        return _news_text()
    if "github" in text:
        return _github_text()

    return ask_gemini(query)
