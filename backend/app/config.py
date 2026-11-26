"""Central place for configuration read from environment variables."""

import os

from dotenv import load_dotenv

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "ai_dashboard")

GITHUB_USERNAME = os.getenv("GITHUB_USERNAME", "octocat")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")  # optional, raises the GitHub rate limit

DEFAULT_CITY = os.getenv("DEFAULT_CITY", "Pune")

ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,https://ai-agent-dashboard-eta-fawn.vercel.app",
    ).split(",")
    if origin.strip()
]

REQUEST_TIMEOUT = 10  # seconds, for every outgoing HTTP call
