import pytest
from unittest.mock import patch, MagicMock
from app.services.weather_service import WeatherService
from httpx import HTTPStatusError, Response

@pytest.fixture
def weather_service():
    return WeatherService()

@patch("app.services.weather_service.GeocodingService.get_coordinates")
@patch("app.services.weather_service.WeatherService._fetch_weather")
@patch("app.services.weather_service.CacheClient.get")
@patch("app.services.weather_service.CacheClient.set")
def test_get_weather_cache_hit(mock_set, mock_get_cache, mock_fetch_weather, mock_get_coords, weather_service):
    # Simulate cache hit
    mock_get_cache.return_value = {"temp": 25}
    result = weather_service.get_weather_by_city("London")
    assert result["source"] == "cache"
    assert result["data"]["temp"] == 25

@patch("app.services.weather_service.GeocodingService.get_coordinates")
@patch("app.services.weather_service.WeatherService._fetch_weather")
@patch("app.services.weather_service.CacheClient.get")
@patch("app.services.weather_service.CacheClient.set")
def test_get_weather_upstream(mock_set, mock_get_cache, mock_fetch_weather, mock_get_coords, weather_service):
    # Cache miss
    mock_get_cache.return_value = None
    mock_get_coords.return_value = {"latitude": 51.5074, "longitude": -0.1278, "city": "London", "country": "GB"}
    mock_fetch_weather.return_value = ({"current_weather": {"temp": 25}}, 200)

    result = weather_service.get_weather_by_city("London")
    assert result["source"] == "upstream"
    assert result["data"]["city"] == "London"
    mock_set.assert_called_once()



@patch("app.services.weather_service.GeocodingService.get_coordinates")
@patch("app.services.weather_service.WeatherService._fetch_weather")
@patch("app.services.weather_service.CacheClient.get")
@patch("app.services.weather_service.CacheClient.set")
def test_weather_cache_hit(mock_set, mock_get_cache, mock_fetch_weather, mock_get_coords, weather_service):
    # Simulate cache hit
    mock_get_cache.return_value = {"temp": 25}
    result = weather_service.get_weather_by_city("London")
    assert result["source"] == "cache"
    assert result["data"]["temp"] == 25
    mock_set.assert_not_called()  # Cache set should NOT be called on hit

@patch("app.services.weather_service.GeocodingService.get_coordinates")
@patch("app.services.weather_service.WeatherService._fetch_weather")
@patch("app.services.weather_service.CacheClient.get")
@patch("app.services.weather_service.CacheClient.set")
def test_weather_cache_miss(mock_set, mock_get_cache, mock_fetch_weather, mock_get_coords, weather_service):
    # Simulate cache miss
    mock_get_cache.return_value = None
    mock_get_coords.return_value = {"latitude": 51.5074, "longitude": -0.1278, "city": "London", "country": "GB"}
    mock_fetch_weather.return_value = ({"current_weather": {"temp": 25}}, 200)

    result = weather_service.get_weather_by_city("London")
    assert result["source"] == "upstream"
    assert result["data"]["city"] == "London"
    mock_set.assert_called_once()  # Cache set should be called on miss



def test_fetch_weather_api_failure(weather_service):
    # Patch the HTTP client to simulate an API failure
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = HTTPStatusError(
        "Error", request=MagicMock(), response=MagicMock(status_code=502)
    )

    with patch.object(weather_service._http_client, "get", return_value=mock_response):
        with pytest.raises(HTTPStatusError):
            weather_service._fetch_weather(51.5074, -0.1278)