import streamlit as st
import tempfile
import os

from core.parser import load_openapi_file
from core.generator import extract_operations, generate_tool_definition
from core.exporter import generate_skill_markdown, export_tools, export_skill
from core.reviewer import edit_tool


st.set_page_config(
    page_title="Tool Synthesizer",
    page_icon="🛠️",
    layout="wide"
)

st.title("🛠️ Tool Synthesizer")
st.subheader("Convert OpenAPI Specifications into Agent Skills")

st.write(
    "Upload an OpenAPI specification to generate "
    "agent tool definitions and skill documentation."
)
# Initialize session state
if "generated_tools" not in st.session_state:
    st.session_state.generated_tools = []

if "api_spec" not in st.session_state:
    st.session_state.api_spec = None

if "skill_name" not in st.session_state:
    st.session_state.skill_name = "Generated API Skill"


st.divider()
st.header("📂 Upload OpenAPI Specification")

uploaded_file = st.file_uploader(
    "Choose a JSON or YAML file",
    type=["json", "yaml", "yml"]
)

if uploaded_file is not None:
    st.write("Uploaded File:", uploaded_file.name)

    if st.button("Validate and Generate Tools"):
        temp_path = None

        try:
            suffix = os.path.splitext(uploaded_file.name)[1]

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=suffix
            ) as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            spec = load_openapi_file(temp_path)
            operations = extract_operations(spec)

            generated_tools = [
                generate_tool_definition(operation)
                for operation in operations
            ]

            st.session_state.api_spec = spec
            st.session_state.generated_tools = generated_tools
            st.session_state.skill_name = (
                spec.get("info", {}).get("title", "Generated API")
                + " Skill"
            )

            st.success("Specification processed successfully!")

        except Exception as e:
            st.error(f"Processing failed: {e}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
# Display results outside the button block
if st.session_state.api_spec is not None:

    spec = st.session_state.api_spec
    generated_tools = st.session_state.generated_tools

    st.divider()
    st.header("📋 Specification Details")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("OpenAPI Version", spec["openapi"])

    with col2:
        st.metric(
            "API Title",
            spec.get("info", {}).get("title", "N/A")
        )

    with col3:
        st.metric("Total Paths", len(spec.get("paths", {})))

    with st.expander("View Original Specification"):
        st.json(spec)

    st.divider()
    st.header("⚙️ Generated Agent Tools")

    if not generated_tools:
        st.warning("No supported API operations found.")

    for index, tool in enumerate(generated_tools):

        with st.expander(f"Tool {index + 1}: {tool['name']}"):

            st.write("Description:", tool["description"])
            st.write("Risk Flags:", tool["risk_flags"])
            st.write(
                "Requires Confirmation:",
                tool["requires_confirmation"]
            )

            st.json(tool["parameters"])  
    # Review and Edit
    st.divider()
    st.header("📝 Review and Edit Tools")

    for index, tool in enumerate(generated_tools):

        with st.form(key=f"edit_form_{index}"):

            st.subheader(f"Edit: {tool['name']}")

            new_name = st.text_input(
                "Tool Name",
                value=tool["name"],
                key=f"name_{index}"
            )

            new_description = st.text_area(
                "Tool Description",
                value=tool["description"],
                key=f"description_{index}"
            )

            submitted = st.form_submit_button("Save Changes")

            if submitted:
                updated_tool = edit_tool(
                    tool,
                    new_name=new_name.strip() or None,
                    new_description=new_description.strip() or None
                )

                st.session_state.generated_tools[index] = updated_tool
                st.success("Tool updated successfully!") 
    # Generate Skill Documentation
    st.divider()
    st.header("📄 Generated Skill Documentation")

    skill_markdown = generate_skill_markdown(
        st.session_state.generated_tools,
        skill_name=st.session_state.skill_name
    )

    st.subheader("👀 Skill.md Preview")
    st.markdown(skill_markdown)

    st.download_button(
        label="⬇️ Download skill.md",
        data=skill_markdown,
        file_name="skill.md",
        mime="text/markdown"
    )

    if st.button("📦 Export Skill Package"):

        skill_path = export_skill(
            st.session_state.generated_tools,
            output_path="output/skill.md",
            skill_name=st.session_state.skill_name
        )

        tools_path = export_tools(
            st.session_state.generated_tools,
            output_path="output/tools.json"
        )

        st.success("Skill package exported successfully!")
        st.write("Skill File:", skill_path)
        st.write("Tools File:", tools_path)


st.divider()
st.caption("Tool Synthesizer | Cehpoint Internship Project")                                      