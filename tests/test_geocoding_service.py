import pytest
from unittest.mock import patch
from app.services.geocoding_service import GeocodingService

@pytest.fixture
def geocoding_service():
    return GeocodingService()

@patch("httpx.Client.get")
def test_get_coordinates_success(mock_get, geocoding_service):
    mock_get.return_value.json.return_value = {
        "results": [
            {
                "latitude": 51.5074,
                "longitude": -0.1278,
                "name": "London",
                "country": "GB",
            }
        ]
    }
    mock_get.return_value.status_code = 200

    result = geocoding_service.get_coordinates("London")
    assert result["city"] == "London"
    assert result["country"] == "GB"

@patch("httpx.Client.get")
def test_get_coordinates_not_found(mock_get, geocoding_service):
    mock_get.return_value.json.return_value = {"results": []}
    mock_get.return_value.status_code = 200

    with pytest.raises(ValueError):
        geocoding_service.get_coordinates("InvalidCity")
