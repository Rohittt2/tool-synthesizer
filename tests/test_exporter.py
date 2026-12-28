
import json
from core.exporter import export_tools, generate_skill_markdown, export_skill


def test_export_tools(tmp_path):
    tools = [
        {
            "name": "getWeather",
            "description": "Get current weather",
            "parameters": {"type": "object"}
        }
    ]

    output_file = tmp_path / "tools.json"

    export_tools(tools, str(output_file))

    assert output_file.exists()

    with open(output_file, "r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data[0]["name"] == "getWeather"
def test_generate_skill_markdown():
    tools = [
        {
            "name": "getWeather",
            "description": "Get current weather",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"}
                }
            },
            "risk_flags": [],
            "requires_confirmation": False
        }
    ]

    markdown = generate_skill_markdown(tools)

    assert "# Generated API Skill" in markdown
    assert "getWeather" in markdown
    assert "Get current weather" in markdown
    assert "Safety Notes" in markdown


def test_export_skill(tmp_path):
    tools = [
        {
            "name": "deleteUser",
            "description": "Delete a user",
            "parameters": {"type": "object"},
            "risk_flags": ["destructive"],
            "requires_confirmation": True
        }
    ]

    output_file = tmp_path / "skill.md"

    export_skill(tools, str(output_file))

    assert output_file.exists()

    content = output_file.read_text(encoding="utf-8")

    assert "# Generated API Skill" in content
    assert "deleteUser" in content
    assert "destructive" in content
    assert "Requires Confirmation" in content