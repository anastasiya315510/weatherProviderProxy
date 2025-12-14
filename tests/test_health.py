import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app

client = TestClient(app)

import redis

def test_readiness_redis_down():
    # Patch redis.Redis.ping to raise RedisError
    with patch("redis.Redis.ping", side_effect=redis.RedisError("Redis down")):
        response = client.get("/health/ready")
        assert response.status_code == 503
        assert response.json()["detail"] == "Redis not available"

