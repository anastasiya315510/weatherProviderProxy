import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from app.core.config import settings
from app.core.decorators import log_execution_aspect
from app.core.logging import get_logger


logger = get_logger("geocoding_service")

class GeocodingService:
    def __init__(self):
        self._client = httpx.Client(timeout=5.0)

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
    def get_coordinates(self, city: str) -> dict:
        """
        Get coordinates for a city.
        - Retries automatically on transient HTTP failures.
        - Raises ValueError if city is not found.
        """
        response = self._client.get(
            settings.GEOCODING_API_BASE,
            params={"name": city, "count": 1},
        )
        response.raise_for_status()

        data = response.json()
        if not data.get("results"):
            raise ValueError(f"City '{city}' not found")

        result = data["results"][0]
        return {
            "latitude": result["latitude"],
            "longitude": result["longitude"],
            "city": result["name"],
            "country": result.get("country"),
            "status_code": response.status_code
        }
