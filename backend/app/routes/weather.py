from fastapi import APIRouter, Query

from app import config
from app.services import weather_service
from app.services.errors import ServiceError

router = APIRouter(prefix="/weather", tags=["Weather"])


def _clean_city(city: str) -> str:
    city = city.strip()
    if not city:
        raise ServiceError("City is required.", 400)
    return city


@router.get("")
def current_weather(city: str = Query(config.DEFAULT_CITY, max_length=100)):
    return weather_service.get_current_weather(_clean_city(city))


@router.get("/forecast")
def forecast(city: str = Query(config.DEFAULT_CITY, max_length=100)):
    return weather_service.get_forecast(_clean_city(city))
