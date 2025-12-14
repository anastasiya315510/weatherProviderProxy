from pydantic import BaseModel
from typing import Optional


class WeatherResponse(BaseModel):
    city: str
    country: Optional[str]
    weather: dict
