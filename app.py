import streamlit as st
import json
from google import genai

st.set_page_config(
    page_title="AI Automation Hub",
    page_icon="🤖"
)

st.title("🤖 AI Automation Hub")
st.subheader("Your intelligent AI assistant")

# Connect to Gemini
try:
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )
    ai_ready = True
except Exception:
    ai_ready = False

# AI Assistant
st.header("✨ AI Assistant")

prompt = st.text_area(
    "What would you like AI to help you with?",
    placeholder="Example: Give me 10 YouTube video ideas..."
)

if st.button("Generate with AI"):
    if not ai_ready:
        st.error("AI connection unavailable. Check your API settings.")
    elif prompt:
        with st.spinner("Gemini is thinking..."):
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                st.markdown(response.text)

            except Exception as e:
                st.error(f"Something went wrong: {e}")
    else:
        st.warning("Please enter a request.")

# Workflow Builder
st.divider()
st.header("⚙️ Workflow Builder")

if "workflows" not in st.session_state:
    st.session_state.workflows = []

name = st.text_input("Workflow Name")

description = st.text_area(
    "What should this workflow accomplish?"
)

actions = st.multiselect(
    "Select workflow actions",
    [
        "Content Creation",
        "Email Automation",
        "Research",
        "Data Processing",
        "Customer Support",
        "Social Media Management"
    ]
)

if st.button("Create Workflow"):
    if name and actions:
        workflow = {
            "name": name,
            "description": description,
            "actions": actions
        }

        st.session_state.workflows.append(workflow)
        st.success("Workflow created successfully!")
    else:
        st.warning("Enter a name and select an action.")

st.header("Your Workflows")

for workflow in st.session_state.workflows:
    with st.expander(workflow["name"]):
        st.write(workflow["description"])
        st.write("Actions:", ", ".join(workflow["actions"]))

if st.session_state.workflows:
    data = json.dumps(
        st.session_state.workflows,
        indent=4
    )

    st.download_button(
        "Download Workflows",
        data=data,
        file_name="my_workflows.json",
        mime="application/json"
    )