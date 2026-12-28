
from core.schema_builder import (
    build_parameter_schema,
    build_request_body_schema
)

from core.risk_detector import detect_risks


def extract_operations(spec):
    """
    Extract supported API operations from OpenAPI specification.
    """

    operations = []

    for path, methods in spec.get("paths", {}).items():

        for method, details in methods.items():

            if method.lower() not in [
                "get", "post", "put", "patch", "delete"
            ]:
                continue

            operation = {
                "path": path,
                "method": method.upper(),
                "operationId": details.get("operationId"),
                "summary": details.get("summary", ""),
                "description": details.get("description", ""),
                "parameters": details.get("parameters", []),
                "requestBody": details.get("requestBody", {})
            }

            operations.append(operation)

    return operations


def generate_tool_definition(operation):
    """
    Generate an agent tool definition from an API operation.
    """

    # Build parameter schema
    parameters = build_parameter_schema(
        operation.get("parameters", [])
    )

    # Extract request body schema
    request_body = operation.get("requestBody", {})

    if request_body:

        request_body_schema = build_request_body_schema(
            request_body
        )

        if request_body_schema:

            parameters["properties"]["body"] = request_body_schema

            if request_body.get("required", False):
                parameters.setdefault("required", []).append("body")

    # Detect operation risks
    risks = detect_risks(operation)

    # Generate final tool definition
    tool = {
        "name": operation.get("operationId") or "unnamed_tool",

        "description": (
            operation.get("summary")
            or operation.get("description")
            or ""
        ),

        "parameters": parameters,

        "risk_flags": risks["risk_flags"],

        "requires_confirmation": risks["requires_confirmation"]
    }

    return tool
