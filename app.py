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
        "v1beta/models/gemini-3.5-flash:generateContent"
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

# YouTube Content Generator
st.divider()
st.header("🎬 YouTube Content Generator")

st.write(
    "Create original content for your faceless YouTube channel."
)

niche = st.selectbox(
    "Choose your YouTube niche",
    [
        "Personal Finance",
        "AI and Technology",
        "Business and Entrepreneurship",
        "Psychology",
        "History",
        "True Crime",
        "Luxury Lifestyle",
        "Geography",
        "Quiz and Trivia",
        "Book Summaries"
    ]
)

video_topic = st.text_input(
    "Enter your video topic",
    placeholder="Example: 7 habits that make people successful"
)

video_length = st.selectbox(
    "Choose video length",
    [
        "YouTube Short (under 60 seconds)",
        "3–5 minutes",
        "5–10 minutes",
        "10–15 minutes",
        "15–20 minutes"
    ]
)

video_tone = st.selectbox(
    "Choose your video style",
    [
        "Educational",
        "Storytelling",
        "Engaging and entertaining",
        "Professional",
        "Suspenseful"
    ]
)

if st.button("🚀 Generate YouTube Content"):
    if video_topic.strip():

        youtube_prompt = f"""
Act as a professional YouTube content strategist,
documentary scriptwriter, researcher and video producer.

Your job is to create a high-quality, original YouTube
video package that is genuinely useful for real production.

VIDEO DETAILS:
Niche: {niche}
Topic: {video_topic}
Target Length: {video_length}
Style: {video_tone}

IMPORTANT QUALITY RULES:

1. ORIGINALITY
- Create original scripts, not generic AI-sounding content.
- Avoid repetitive introductions and unnecessary filler.
- Use natural, conversational narration.
- Make the content interesting enough to keep viewers watching.

2. ACCURACY
- Never invent statistics, facts, quotes or research.
- Never present assumptions as confirmed facts.
- Do not promise guaranteed earnings or results.
- Clearly identify information that needs verification.
- If reliable sources are unavailable, say so.

3. AUDIENCE RETENTION
- Start with a powerful opening hook.
- Build curiosity throughout the video.
- Use storytelling, examples and smooth transitions.
- Avoid unnecessarily repeating information.
- End with a natural call to action.

GENERATE THE FOLLOWING:

SECTION 1: VIDEO TITLES
Create three compelling titles that are interesting,
accurate and relevant to the topic.

SECTION 2: VIDEO HOOK
Write an engaging opening that captures attention
within the first 15–30 seconds.

SECTION 3: COMPLETE VIDEO SCRIPT
Write a detailed narration suitable for the selected
video length.

Include:
- A strong introduction.
- Well-developed main sections.
- Practical examples.
- Smooth transitions.
- A memorable conclusion.

SECTION 4: VISUAL DIRECTION
Suggest suitable footage, screen recordings, images
and animations for the different parts of the video.

SECTION 5: EDITING GUIDANCE
Recommend captions, transitions, sound effects,
background music and important editing moments.

SECTION 6: YOUTUBE DESCRIPTION
Write a natural, searchable video description.
Include relevant keywords without keyword stuffing.

SECTION 7: VIDEO TAGS
Generate 15 relevant YouTube tags.

SECTION 8: THUMBNAIL IDEAS
Provide three clickable thumbnail concepts.
Include suggested text and visual composition.

SECTION 9: FACT-CHECKING NOTES
List important claims, statistics, prices or product
features that should be independently verified before
publishing.

FINAL REQUIREMENTS:
- Make the output practical and production-ready.
- Avoid exaggerated claims and misleading clickbait.
- Do not copy existing creators.
- Prioritize audience value over unnecessary length.
- Make every section clear and professionally organized.
"""

        try:
            with st.spinner("Creating your YouTube content..."):
                youtube_result = ask_gemini(youtube_prompt)

            st.success("Your YouTube content is ready!")
            st.markdown(youtube_result)

            st.download_button(
                "📥 Download Your Content",
                data=youtube_result,
                file_name="youtube_content.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(str(e))

    else:
        st.warning("Please enter a video topic.")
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