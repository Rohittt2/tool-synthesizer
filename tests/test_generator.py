
from core.risk_detector import detect_risks
from core.parser import load_openapi_file
from core.generator import extract_operations, generate_tool_definition


def test_extract_operations():
    spec = load_openapi_file("samples/weather.json")

    operations = extract_operations(spec)

    assert len(operations) == 1
    assert operations[0]["method"] == "GET"


def test_generate_tool_definition():
    spec = load_openapi_file("samples/weather.json")
    operations = extract_operations(spec)

    tool = generate_tool_definition(operations[0])

    assert tool["name"] == "getWeather"
    assert tool["description"] == "Get current weather"
    assert tool["parameters"]["required"] == ["city"]


def test_generate_tool_with_request_body():

    operation = {
        "path": "/users",
        "method": "POST",
        "operationId": "createUser",
        "summary": "Create a new user",
        "parameters": [],
        "requestBody": {
            "required": True,
            "content": {
                "application/json": {
                    "schema": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string"},
                            "email": {"type": "string"}
                        }
                    }
                }
            }
        }
    }

    tool = generate_tool_definition(operation)

    assert tool["name"] == "createUser"
    assert "body" in tool["parameters"]["properties"]
    assert "body" in tool["parameters"]["required"]
    assert tool["requires_confirmation"] is True
