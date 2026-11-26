from fastapi import APIRouter

from app.services import news_service

router = APIRouter(prefix="/news", tags=["News"])


@router.get("")
def latest_news():
    return news_service.get_tech_news()
