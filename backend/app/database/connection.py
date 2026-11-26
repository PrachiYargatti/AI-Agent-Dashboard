from pymongo import MongoClient
from pymongo.collection import Collection

from app import config
from app.services.errors import ServiceError

_client = None


def get_tasks_collection() -> Collection:
    """Create the MongoDB client lazily so the API can start without a database."""
    global _client

    if _client is None:
        if not config.MONGO_URI:
            raise ServiceError("Database is not configured.", 503)
        _client = MongoClient(config.MONGO_URI, serverSelectionTimeoutMS=5000)

    return _client[config.MONGO_DB_NAME]["tasks"]
