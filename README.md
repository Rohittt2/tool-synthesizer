# Tool Synthesizer
### From OpenAPI Specification to Tested Agent Skill

## 1. Project Overview

Tool Synthesizer is a Python-based application designed to convert OpenAPI specifications into AI agent tool definitions.

It reads OpenAPI JSON and YAML files, validates their structure, extracts API operations, builds JSON Schema parameters, and generates tool definitions that can be used by AI agents.

## 2. Project Objectives

- Import OpenAPI 3.0 and 3.1 specifications.
- Validate API specifications.
- Extract API endpoints and HTTP methods.
- Generate JSON Schema parameters.
- Convert API operations into agent tool definitions.
- Export generated tools as JSON files.

## 3. Technologies Used

- Python
- JSON
- YAML
- PyYAML
- OpenAPI Spec Validator
- JSON Schema
- Pytest

## 4. Project Structure

```text
tool-synthesizer/
│
├── core/
│   ├── __init__.py
│   ├── parser.py
│   ├── validator.py
│   ├── generator.py
│   ├── schema_builder.py
│   └── exporter.py
│
├── samples/
│   └── weather.json
│
├── tests/
│   ├── __init__.py
│   ├── test_parser.py
│   ├── test_validator.py
│   ├── test_generator.py
│   ├── test_schema_builder.py
│   └── test_exporter.py
│
├── output/
├── app.py
├── requirements.txt
└── README.md
```

## 5. Installation

Clone or download the project repository.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 6. Running the Tests

Run all automated tests:

```bash
python -m pytest tests -v
```

## 7. Current Features

- OpenAPI JSON and YAML file parsing.
- OpenAPI specification validation.
- API operation extraction.
- Parameter-to-JSON-Schema conversion.
- AI agent tool definition generation.
- JSON tool definition export.

## 8. Sample Input

The project currently includes a sample Weather API specification:

`samples/weather.json`

It contains a GET endpoint:

`/weather`

with a required query parameter:

`city`

## 9. Generated Output

Generated agent tool definitions are exported to:

`output/tools.json`

## 10. Testing Results

The current implementation has passed all 7 automated tests using Pytest.

## 11. Future Development

- Support for path parameters and request bodies.
- Improved JSON Schema generation.
- Tool examples and descriptions.
- Risk detection for sensitive and destructive operations.
- Agent skill.md generation.
- Web-based review interface.
- CLI support.
- Mock API testing and package export.

## 12. Project Status

Day 1 foundation and initial tool generation implementation completed.

Further features are planned for the upcoming development stages.

## Demo Video

Watch the project demo:
[Click here to watch the demo]((https://drive.google.com/file/d/1IRYVYRdW14JJ7ybOWQsNDP9qbdqviBpx/view?usp=sharing))
