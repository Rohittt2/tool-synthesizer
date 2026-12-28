
import json
import os


def export_tools(tools, output_path="output/tools.json"):
    """
    Export generated tool definitions into a JSON file.
    """

    directory = os.path.dirname(output_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(tools, file, indent=4)

    return output_path


def generate_skill_markdown(tools, skill_name="Generated API Skill"):
    """
    Generate skill documentation in Markdown format.
    """

    lines = [
        f"# {skill_name}",
        "",
        "## Description",
        "",
        "This skill provides tools generated from an OpenAPI specification.",
        "",
        "## Available Tools",
        ""
    ]

    for tool in tools:

        lines.extend([
            f"### {tool.get('name', 'unnamed_tool')}",
            "",
            tool.get("description", "No description available."),
            "",
            "**Parameters:**",
            "",
            "```json",
            json.dumps(tool.get("parameters", {}), indent=4),
            "```",
            "",
            f"**Risk Flags:** {', '.join(tool.get('risk_flags', [])) or 'None'}",
            "",
            f"**Requires Confirmation:** {tool.get('requires_confirmation', False)}",
            ""
        ])

    lines.extend([
        "## Safety Notes",
        "",
        "- Review generated tools before use.",
        "- Confirm destructive operations before execution.",
        "- Confirm financial operations before execution.",
        "- Handle personal data securely.",
        "- Validate parameters before calling an API.",
        ""
    ])

    return "\n".join(lines)


def export_skill(tools, output_path="output/skill.md",
                 skill_name="Generated API Skill"):
    """
    Export generated skill documentation into Markdown.
    """

    directory = os.path.dirname(output_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    markdown = generate_skill_markdown(tools, skill_name)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(markdown)

    return output_path
