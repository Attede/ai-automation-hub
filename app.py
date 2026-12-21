import streamlit as st
import json

st.set_page_config(
    page_title="AI Automation Hub",
    page_icon="🤖"
)

st.title("🤖 AI Automation Hub")
st.subheader("Your personal workflow builder")

st.write(
    "Create, organize and manage automated workflows."
)

if "workflows" not in st.session_state:
    st.session_state.workflows = []

st.header("Create a New Workflow")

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
        st.warning("Please enter a name and select an action.")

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