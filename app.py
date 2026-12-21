import streamlit as st
import json
import requests

st.set_page_config(
    page_title="AI Automation Hub",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Automation Hub")
st.caption("Your intelligent AI automation workspace")

# Gemini API connection
def ask_gemini(prompt):
    api_key = st.secrets["GEMINI_API_KEY"]

    url = (
        "https://generativelanguage.googleapis.com/"
        "v1beta/models/gemini-2.5-flash:generateContent"
    )

    headers = {
        "Content-Type": "application/json"
    }

    params = {
        "key": api_key
    }

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        params=params,
        json=payload,
        timeout=60
    )

    if response.status_code != 200:
        raise Exception(
            f"Gemini API error ({response.status_code}): "
            f"{response.text}"
        )

    result = response.json()

    return result["candidates"][0]["content"]["parts"][0]["text"]


# AI Assistant
st.header("✨ AI Assistant")

prompt = st.text_area(
    "What would you like AI to help you with?",
    placeholder="Ask me to research, write, plan or automate something..."
)

if st.button("Generate with AI"):
    if prompt.strip():
        try:
            with st.spinner("AI is thinking..."):
                answer = ask_gemini(prompt)

            st.success("Response generated!")
            st.markdown(answer)

        except Exception as e:
            st.error(str(e))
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
    if name.strip() and actions:
        workflow = {
            "name": name,
            "description": description,
            "actions": actions
        }

        st.session_state.workflows.append(workflow)

        st.success("Workflow created successfully!")
    else:
        st.warning("Enter a name and select an action.")


# Display workflows
st.header("Your Workflows")

for workflow in st.session_state.workflows:
    with st.expander(workflow["name"]):
        st.write(workflow["description"])
        st.write("Actions:", ", ".join(workflow["actions"]))


# Download workflows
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