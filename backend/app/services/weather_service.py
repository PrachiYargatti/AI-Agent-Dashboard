from collections import defaultdict
from datetime import datetime

import requests

from app import config
from app.services.errors import ServiceError

BASE_URL = "https://api.openweathermap.org/data/2.5"


def _fetch(endpoint: str, city: str) -> dict:
    if not config.OPENWEATHER_API_KEY:
        raise ServiceError("Weather service is not configured.", 503)

    try:
        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            params={"q": city, "appid": config.OPENWEATHER_API_KEY, "units": "metric"},
            timeout=config.REQUEST_TIMEOUT,
        )
    except requests.RequestException:
        raise ServiceError("Weather service is unreachable.", 502)

    if response.status_code == 404:
        raise ServiceError(f"City '{city}' not found.", 404)
    if response.status_code != 200:
        raise ServiceError("Weather service returned an error.", 502)

    return response.json()


def get_current_weather(city: str) -> dict:
    data = _fetch("weather", city)

    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "condition": data["weather"][0]["main"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
    }


def summarise_forecast(raw: dict, days: int = 5) -> list:
    """Collapse OpenWeather's 3-hourly forecast into one min/max entry per day."""
    by_date = defaultdict(list)

    for entry in raw.get("list", []):
        by_date[entry["dt_txt"][:10]].append(entry["main"]["temp"])

    forecast = []
    for date in sorted(by_date)[:days]:
        temps = by_date[date]
        forecast.append(
            {
                "date": date,
                "day": datetime.strptime(date, "%Y-%m-%d").strftime("%a"),
                "temp_max": round(max(temps), 1),
                "temp_min": round(min(temps), 1),
            }
        )

    return forecast


def get_forecast(city: str) -> list:
    return summarise_forecast(_fetch("forecast", city))


def describe_weather(weather: dict) -> str:
    return (
        f"Weather in {weather['city']}: {weather['temperature']}°C, "
        f"{weather['condition']} (humidity {weather['humidity']}%, "
        f"wind {weather['wind_speed']} m/s)"
    )
