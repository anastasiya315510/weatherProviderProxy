import pytest
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)


@patch("app.services.weather_service.WeatherService.get_weather_by_city")
def test_weather_endpoint(mock_get_weather):
    mock_get_weather.return_value = {"source": "upstream", "data": {"city": "London"}}
    response = client.get("/api/v1/weather?city=London")
    assert response.status_code == 200
    assert response.json()["data"]["city"] == "London"


def test_health_endpoints():
    live_response = client.get("/health/live")
    ready_response = client.get("/health/ready")

    assert live_response.status_code == 200
    assert live_response.json()["status"] == "alive"

    # readiness might fail if Redis is not running, so here we just test structure
    assert ready_response.status_code in [200, 503]
