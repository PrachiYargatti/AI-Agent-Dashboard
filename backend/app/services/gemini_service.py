import logging

import google.generativeai as genai

from app import config
from app.services.errors import ServiceError

logger = logging.getLogger(__name__)

_model = None


def _get_model():
    global _model

    if _model is None:
        if not config.GEMINI_API_KEY:
            raise ServiceError("AI service is not configured.", 503)
        genai.configure(api_key=config.GEMINI_API_KEY)
        _model = genai.GenerativeModel(config.GEMINI_MODEL)

    return _model


def ask_gemini(prompt: str) -> str:
    model = _get_model()

    try:
        return model.generate_content(prompt).text
    except Exception:
        # Log the details server-side; don't leak them to the client.
        logger.exception("Gemini request failed")
        raise ServiceError("The AI service could not process the request right now.", 502)
