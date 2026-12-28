
def review_tool(tool):
    """
    Review and edit a generated tool definition.
    """

    print("\n--- Tool Review ---")

    print("Tool Name:", tool.get("name"))
    print("Description:", tool.get("description"))
    print("Risk Flags:", tool.get("risk_flags", []))
    print(
        "Requires Confirmation:",
        tool.get("requires_confirmation", False)
    )

    return tool

def edit_tool(tool, new_name=None, new_description=None):
    """
    Edit the name and description of a generated tool.
    """

    updated_tool = tool.copy()

    if new_name:
        updated_tool["name"] = new_name

    if new_description:
        updated_tool["description"] = new_description

    return updated_tool


def interactive_edit_tool(tool):
    """
    Allow users to interactively edit a generated tool.
    """

    print("\n--- Edit Tool ---")

    new_name = input(
        f"Enter new name (press Enter to keep {tool['name']}): "
    )

    new_description = input(
        "Enter new description (press Enter to keep current): "
    )

    return edit_tool(
        tool,
        new_name=new_name.strip() or None,
        new_description=new_description.strip() or None
    )
