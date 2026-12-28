
from core.exporter import generate_skill_markdown


def test_skill_markdown_contains_tool_name():
    tools = [
        {
            "name": "getWeather",
            "description": "Get current weather",
            "parameters": {"type": "object"},
            "risk_flags": [],
            "requires_confirmation": False
        }
    ]

    result = generate_skill_markdown(tools)

    assert "getWeather" in result
    assert "Get current weather" in result


def test_skill_markdown_contains_risk_information():
    tools = [
        {
            "name": "deleteUser",
            "description": "Delete a user",
            "parameters": {"type": "object"},
            "risk_flags": ["destructive"],
            "requires_confirmation": True
        }
    ]

    result = generate_skill_markdown(tools)

    assert "destructive" in result
    assert "True" in result


def test_skill_markdown_contains_safety_notes():
    result = generate_skill_markdown([])

    assert "Safety Notes" in result
    assert "Review generated tools before use." in result
