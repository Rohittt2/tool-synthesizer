
from core.parser import load_openapi_file
from core.validator import validate_openapi_spec


def test_valid_openapi_spec():
    spec = load_openapi_file("samples/weather.json")

    is_valid, message = validate_openapi_spec(spec)

    assert is_valid is True
    assert "valid" in message.lower()


def test_invalid_openapi_spec():
    spec = {"invalid": "data"}

    is_valid, message = validate_openapi_spec(spec)

    assert is_valid is False
