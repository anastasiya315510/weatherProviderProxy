import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from app.core.cache import CacheClient
from app.core.config import settings
from app.core.logging import get_logger
from app.services.geocoding_service import GeocodingService
from app.core.decorators import log_execution_aspect

logger = get_logger("weather_service")
class WeatherService:
    def __init__(self):
        self._http_client = httpx.Client(timeout=5.0)
        self._cache = CacheClient()
        self._geocoding = GeocodingService()

    @log_execution_aspect(logger)
    def get_weather_by_city(self, city: str) -> dict:
        """
        Get weather for a city.
        - Check cache first
        - Fetch geocoding coordinates
        - Fetch weather from external provider with retries
        """
        cache_key = f"weather:{city.lower()}"
        cached = self._cache.get(cache_key)
        if cached:
            return {"source": "cache", "data": cached}

        # Get coordinates (with potential retry if you decorate GeocodingService)
        location = self._geocoding.get_coordinates(city)

        # Fetch weather (retries + decorator)
        weather, status_code = self._fetch_weather(location["latitude"], location["longitude"])

        response = {
            "city": location["city"],
            "country": location["country"],
            "weather": weather.get("current_weather"),
            "status_code": status_code
        }

        self._cache.set(cache_key, response)
        return {"source": "upstream", "data": response}

    @log_execution_aspect(logger)
    @retry(
        stop=stop_after_attempt(settings.RETRY_ATTEMPTS),
        wait=wait_exponential(
            multiplier=settings.RETRY_BACKOFF_MULTIPLIER,
            min=settings.RETRY_BACKOFF_MIN,
            max=settings.RETRY_BACKOFF_MAX
        ),
        retry=retry_if_exception_type(httpx.HTTPError),
        reraise=True,
    )
    def _fetch_weather(self, latitude: float, longitude: float):
        """
        Fetch weather from the external API with retries.
        Raises HTTPError if the request fails after retries.
        """
        response = self._http_client.get(
            settings.WEATHER_API_BASE,
            params={"latitude": latitude, "longitude": longitude, "current_weather": True},
        )
        response.raise_for_status()
        return response.json(), response.status_code
