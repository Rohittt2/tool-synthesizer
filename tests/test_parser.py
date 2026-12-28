
from core.parser import load_openapi_file


def test_load_openapi_file():
    data = load_openapi_file("samples/weather.json")

    assert data["info"]["title"] == "Weather API"
    assert data["openapi"] == "3.0.0"
    assert "/weather" in data["paths"]
