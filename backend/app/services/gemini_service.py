"""Small compatibility wrapper for plain Gemini text generation."""

import logging

from google import genai
from app import config
from app.services.errors import ServiceError

logger = logging.getLogger(__name__)


def ask_gemini(prompt: str) -> str:
    if not config.GEMINI_API_KEY:
        raise ServiceError("AI service is not configured.", 503)
    try:
        client = genai.Client(api_key=config.GEMINI_API_KEY)
        response = client.models.generate_content(model=config.GEMINI_MODEL, contents=prompt)
        return (response.text or "").strip()
    except Exception:
        logger.exception("Gemini text generation failed")
        raise ServiceError("The AI service could not process the request right now.", 502)
