import os

import os

class Settings:
    WEATHER_API_BASE = "https://api.open-meteo.com/v1/forecast"
    GEOCODING_API_BASE = "https://geocoding-api.open-meteo.com/v1/search"

    # Redis / Cache
    REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
    CACHE_TTL_SECONDS = int(os.getenv("CACHE_TTL_SECONDS", 600))

    # Retry configuration for upstream services
    RETRY_ATTEMPTS = int(os.getenv("RETRY_ATTEMPTS", 3))
    RETRY_BACKOFF_MIN = int(os.getenv("RETRY_BACKOFF_MIN", 1))  # seconds
    RETRY_BACKOFF_MAX = int(os.getenv("RETRY_BACKOFF_MAX", 10))  # seconds
    RETRY_BACKOFF_MULTIPLIER = float(os.getenv("RETRY_BACKOFF_MULTIPLIER", 1))

settings = Settings()

