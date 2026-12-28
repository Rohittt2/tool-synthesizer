
def build_parameter_schema(parameters):
    """
    Convert OpenAPI parameters into JSON Schema.
    """

    properties = {}
    required = []

    for parameter in parameters or []:

        name = parameter.get("name")

        if not name:
            continue

        schema = parameter.get("schema", {})

        properties[name] = {
            "type": schema.get("type", "string"),
            "description": parameter.get("description", "")
        }

        if parameter.get("required", False):
            required.append(name)

    result = {
        "type": "object",
        "properties": properties
    }

    if required:
        result["required"] = required

    return result


def build_request_body_schema(request_body):
    """
    Extract JSON request body schema from OpenAPI.
    """

    if not request_body:
        return None

    content = request_body.get("content", {})

    json_content = content.get("application/json", {})

    schema = json_content.get("schema")

    return schema
