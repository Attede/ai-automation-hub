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

# Tavily Research Engine
def research_topic(topic):
    api_key = st.secrets["TAVILY_API_KEY"]

    url = "https://api.tavily.com/search"

    payload = {
        "api_key": api_key,
        "query": topic,
        "search_depth": "basic",
        "max_results": 5,
        "include_answer": True
    }

    response = requests.post(
        url,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    return response.json()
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
Act as a professional YouTube documentary producer,
research analyst, scriptwriter and content strategist.

Your task is to create an original, high-quality,
production-ready YouTube package.

VIDEO INFORMATION:
Niche: {niche}
Topic: {video_topic}
Target Length: {video_length}
Style: {video_tone}

STRICT QUALITY CONTROL RULES:

1. FACTUAL ACCURACY
- Never invent statistics, research, studies or quotations.
- Never fabricate source names, URLs or references.
- Distinguish established facts from opinions and assumptions.
- Flag claims that require independent verification.
- Avoid presenting outdated information as current.
- Never promise guaranteed financial or business results.

2. RESEARCH TRANSPARENCY
- Identify important factual claims requiring research.
- Provide real source URLs only when you can confidently
  identify them.
- Never pretend you accessed a source you did not access.
- If you cannot verify a claim, label it UNVERIFIED.
- Recommend authoritative sources for further checking.

3. ORIGINALITY
- Write original narration.
- Avoid generic AI introductions and repetitive phrases.
- Use natural, engaging human-like language.
- Include practical examples and meaningful explanations.
- Avoid copying existing creators or scripts.

4. AUDIENCE RETENTION
- Start with an attention-grabbing hook.
- Create curiosity without misleading viewers.
- Use storytelling and smooth transitions.
- Give viewers a reason to continue watching.
- Avoid unnecessary repetition and filler.

5. FACELESS VIDEO REQUIREMENTS
- Assume the creator never appears on camera.
- Do not recommend talking-head or presenter footage.
- Suggest stock footage, screen recordings, animations,
  graphics, maps and AI-generated visuals where suitable.
- Make every visual suggestion practical for beginners.

6. SCRIPT LENGTH
Use realistic narration speeds of approximately
130-150 spoken words per minute.

Target approximately:
- Under 60 seconds: 80-140 words.
- 3-5 minutes: 390-750 words.
- 5-10 minutes: 650-1,400 words.
- 10-15 minutes: 1,300-2,100 words.
- 15-20 minutes: 1,950-2,800 words.

Prioritize the selected duration.
Include the estimated narration word count.

GENERATE THESE SECTIONS:

SECTION 1: THREE VIDEO TITLES
Create compelling, accurate and searchable titles.

SECTION 2: OPENING HOOK
Write a powerful opening that captures attention
within the first 15-30 seconds.

SECTION 3: COMPLETE VIDEO SCRIPT
Include:
- Introduction.
- Detailed main sections.
- Practical examples.
- Smooth transitions.
- Conclusion and call to action.

SECTION 4: FACELESS VISUAL DIRECTION
Break the video into scenes.
For each scene provide:
- Timestamp.
- Narration.
- Recommended footage or image.
- On-screen text.
- Editing suggestions.

SECTION 5: EDITING AND AUDIO GUIDE
Recommend:
- Background music.
- Sound effects.
- Transitions.
- Caption styles.
- Visual effects.

SECTION 6: YOUTUBE DESCRIPTION
Write an engaging, searchable description.
Include relevant keywords naturally.

SECTION 7: FIFTEEN VIDEO TAGS
Provide relevant search tags.

SECTION 8: THREE THUMBNAIL CONCEPTS
Describe the visual composition and thumbnail text.

SECTION 9: FACT-CHECKING REPORT
List factual claims that need verification.
Identify potential inaccuracies and misleading statements.
Recommend trustworthy sources to consult.
Never invent citations.

SECTION 10: COPYRIGHT AND PRODUCTION NOTES
Identify footage, images and music that require
proper licensing or permission.
Recommend legally usable visual resources.

FINAL QUALITY CHECK:
Before presenting the result, check that:
- The script matches the requested duration.
- The narration sounds natural.
- The content is original.
- The video can be produced without showing a face.
- Unsupported claims are clearly flagged.
- The visuals match the narration.
- No earnings or results are guaranteed.

Make the final output detailed, professional and useful
to someone producing a real YouTube video.
"""

                        try:
            with st.spinner("Creating your YouTube content..."):
                research_data = research_topic(f"{niche}: {video_topic}")

                research_sources = research_data.get("results", [])

                research_context = "\n\n".join(
                    [
                        f"Title: {item.get('title', '')}\n"
                        f"URL: {item.get('url', '')}\n"
                        f"Information: {item.get('content', '')[:1200]}"
                        for item in research_sources
                    ]
                )

                youtube_prompt += f"""

RESEARCH MATERIAL FROM TAVILY:

{research_data.get('answer', '')}

SOURCE DETAILS:
{research_context}

IMPORTANT:
Use this research to support factual claims.
Include the actual source URLs in the final report.
Do not invent sources or citations.
If research is insufficient, clearly say so.
"""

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