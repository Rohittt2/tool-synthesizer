# Tool Synthesizer: From OpenAPI Spec to Tested Agent Skill

## About the Project

Tool Synthesizer is a Python-based application that converts OpenAPI specifications into agent-ready tools. It helps developers generate tool definitions, create skill instructions, review generated tools, and test API endpoints.

## Features

- Supports OpenAPI specification input.
- Validates API specifications.
- Automatically generates agent tool definitions.
- Creates JSON Schema parameters.
- Detects potentially risky operations.
- Adds confirmation requirements for risky tools.
- Generates a `skill.md` file.
- Allows users to review and edit generated tools.
- Tests API endpoints using a mock testing system.
- Provides a Streamlit-based user interface.

## Technologies Used

- Python
- Streamlit
- JSON
- YAML
- Pytest
- OpenAPI

## Project Structure

```text
tool-synthesizer/
│
├── app.py
├── core/
├── output/
├── samples/
├── tests/
├── requirements.txt
└── README.md
```

## Installation

1. Clone or download the project.
2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the environment.

Windows:

```bash
.venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Run Tests

```bash
python -m pytest -v
```

## Sample Input

A sample OpenAPI specification is available in the `samples/` folder.

## Generated Output

The generated files are saved in the `output/` folder:

- `tools.json`
- `skill.md`

## Testing

The project includes automated tests for parsing, validation, tool generation, risk detection, reviewing, exporting, and mock API testing.

## Author

Developed as part of the Cehpoint internship project.

## License

For educational and internship purposes.
