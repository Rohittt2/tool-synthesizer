
from openapi_spec_validator import validate


def validate_openapi_spec(spec):
    """
    Validate an OpenAPI specification.
    """

    try:
        validate(spec)
        return True, "OpenAPI specification is valid."

    except Exception as error:
        return False, str(error)

