
from core.schema_builder import build_parameter_schema


def test_build_parameter_schema():
    parameters = [
        {
            "name": "city",
            "in": "query",
            "required": True,
            "schema": {"type": "string"},
            "description": "Name of the city"
        }
    ]

    schema = build_parameter_schema(parameters)

    assert schema["type"] == "object"
    assert schema["properties"]["city"]["type"] == "string"
    assert schema["required"] == ["city"]
