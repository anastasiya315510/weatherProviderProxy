from fastapi import APIRouter, HTTPException, Query

from app.services.weather_service import WeatherService

router = APIRouter()
weather_service = WeatherService()


@router.get("/weather")
def get_weather(city: str = Query(..., min_length=1)):
        return weather_service.get_weather_by_city(city)



