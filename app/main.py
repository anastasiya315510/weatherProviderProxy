from fastapi import FastAPI

from app.api.v1.weather import router as weather_router
from app.core.exception_handlers import value_error_handler, runtime_error_handler
from app.core.middleware import RequestLoggingMiddleware
from app.api.health import router as health_router

app = FastAPI(title="Weather Proxy API")
app.add_middleware(RequestLoggingMiddleware)
# Global handlers
app.add_exception_handler(ValueError, value_error_handler)
app.add_exception_handler(RuntimeError, runtime_error_handler)
app.include_router(weather_router, prefix="/api/v1")
app.include_router(health_router)
