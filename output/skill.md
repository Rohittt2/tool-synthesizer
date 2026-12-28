# Weather API Skill

## Description

This skill provides tools generated from an OpenAPI specification.

## Available Tools

### getWeather with me

Get current weather

**Parameters:**

```json
{
    "type": "object",
    "properties": {
        "city": {
            "type": "string",
            "description": "Name of the city"
        }
    },
    "required": [
        "city"
    ]
}
```

**Risk Flags:** None

**Requires Confirmation:** False

## Safety Notes

- Review generated tools before use.
- Confirm destructive operations before execution.
- Confirm financial operations before execution.
- Handle personal data securely.
- Validate parameters before calling an API.
