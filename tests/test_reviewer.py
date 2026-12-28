from core.reviewer import (
    review_tool,
    edit_tool,
    interactive_edit_tool
)

from core.reviewer import review_tool, edit_tool
from core.reviewer import review_tool


def test_review_tool_returns_tool():
    tool = {
        "name": "getWeather",
        "description": "Get current weather",
        "parameters": {"type": "object"},
        "risk_flags": [],
        "requires_confirmation": False
    }

    result = review_tool(tool)

    assert result == tool
    assert result["name"] == "getWeather"


def test_edit_tool_name():
    tool = {
        "name": "getWeather",
        "description": "Get current weather"
    }

    result = edit_tool(tool, new_name="fetchWeather")

    assert result["name"] == "fetchWeather"


def test_edit_tool_description():
    tool = {
        "name": "getWeather",
        "description": "Get current weather"
    }

    result = edit_tool(
        tool,
        new_description="Fetch weather information"
    )

    assert result["description"] == "Fetch weather information"


def test_edit_tool_does_not_modify_original():
    tool = {
        "name": "getWeather",
        "description": "Get current weather"
    }

    edit_tool(tool, new_name="fetchWeather")

    assert tool["name"] == "getWeather"


def test_interactive_edit_tool(monkeypatch):
    tool = {
        "name": "getWeather",
        "description": "Get current weather"
    }

    inputs = iter(["fetchWeather", "Fetch weather information"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = interactive_edit_tool(tool)

    assert result["name"] == "fetchWeather"
    assert result["description"] == "Fetch weather information"


def test_interactive_edit_keep_original(monkeypatch):
    tool = {
        "name": "getWeather",
        "description": "Get current weather"
    }

    inputs = iter(["", ""])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = interactive_edit_tool(tool)

    assert result["name"] == "getWeather"
    assert result["description"] == "Get current weather"
