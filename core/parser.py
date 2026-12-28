import json
import yaml


def load_openapi_file(file_path):
    """
    Load and validate JSON or YAML file format.
    """

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        if not content.strip():
            raise ValueError("The uploaded file is empty.")

        if file_path.endswith(".json"):
            try:
                data = json.loads(content)
            except json.JSONDecodeError:
                raise ValueError("Invalid JSON format.")

        elif file_path.endswith((".yaml", ".yml")):
            try:
                data = yaml.safe_load(content)
            except yaml.YAMLError:
                raise ValueError("Invalid YAML format.")

        else:
            raise ValueError("Unsupported file format.")

        if not isinstance(data, dict):
            raise ValueError("OpenAPI specification must be a JSON or YAML object.")

        if "openapi" not in data:
            raise ValueError("Missing OpenAPI version. This is not a valid OpenAPI specification.")

        if not str(data["openapi"]).startswith(("3.0.", "3.1.")):
            raise ValueError("Only OpenAPI 3.0 and 3.1 specifications are supported.")

        if "info" not in data or "paths" not in data:
            raise ValueError("Invalid OpenAPI specification: info or paths section is missing.")

        return data

    except UnicodeDecodeError:
        raise ValueError("File encoding is not supported. Please upload a UTF-8 file.")