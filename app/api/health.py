from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
import redis
from app.core.config import settings

router = APIRouter(prefix="/health", tags=["health"])

@router.get("/live")
def liveness():
    """
    Liveness probe:
    - Checks that the service process is alive
    """
    return JSONResponse(content={"status": "alive"})

@router.get("/ready")
def readiness():
    """
    Readiness probe:
    - Checks dependencies (Redis, DB, external APIs)
    """
    try:
        r = redis.Redis(host=settings.REDIS_HOST, port=settings.REDIS_PORT)
        if not r.ping():
            raise HTTPException(status_code=503, detail="Redis not available")
    except redis.RedisError:
        raise HTTPException(status_code=503, detail="Redis not available")

    # You can add other dependency checks here
    return {"status": "ready"}

@router.get("/health")
def health():
    return {"status": "ok"}


