from fastapi import APIRouter, Query

from app import config
from app.services import github_service

router = APIRouter(prefix="/github", tags=["GitHub"])


@router.get("")
def github_activity(username: str = Query(config.GITHUB_USERNAME, max_length=60)):
    return github_service.get_recent_activity(username)
