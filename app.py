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

st.write("Create original, researched content for your faceless YouTube channel.")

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

        try:
            with st.spinner("Researching your topic..."):

                research_data = research_topic(
                    f"{niche}: {video_topic}"
                )

                research_sources = research_data.get("results", [])

                research_context = "\n\n".join(
                    [
                        f"Title: {item.get('title', '')}\n"
                        f"URL: {item.get('url', '')}\n"
                        f"Information: {item.get('content', '')[:1200]}"
                        for item in research_sources
                    ]
                )

            youtube_prompt = f"""
Act as a professional YouTube documentary producer,
research analyst, scriptwriter and content strategist.

VIDEO INFORMATION:
Niche: {niche}
Topic: {video_topic}
Target Length: {video_length}
Style: {video_tone}

RESEARCH SUMMARY:
{research_data.get('answer', '')}

RESEARCH SOURCES:
{research_context}

RESEARCH RULES:
- Use the supplied research to support factual claims.
- Include actual source URLs.
- Never invent statistics, quotations or sources.
- Clearly identify unsupported or uncertain claims.
- Distinguish facts from opinions.
- Do not guarantee financial or business results.
- If research is insufficient, say so.

CONTENT REQUIREMENTS:

1. Create three compelling YouTube titles.
2. Write an attention-grabbing opening hook.
3. Write a complete, original video script.
4. Include practical examples and smooth transitions.
5. Create detailed faceless visual directions.
6. Include scene timestamps, narration and on-screen text.
7. Recommend editing techniques, music and sound effects.
8. Write an SEO-friendly YouTube description.
9. Provide fifteen relevant video tags.
10. Create three thumbnail concepts.
11. Include a fact-checking report with source URLs.
12. Include copyright and production recommendations.

SCRIPT QUALITY:
- Match the requested video duration.
- Use natural, engaging narration.
- Avoid repetitive AI-sounding language.
- Never recommend talking-head footage.
- Make visual suggestions practical for beginners.
- Flag claims that need further verification.

Make the final output detailed, professional
and useful to someone producing a real YouTube video.
"""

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
            st.error(f"Generation error: {e}")

    else:
        st.warning("Please enter a video topic.")
        # Faceless Video Production Assistant
st.divider()
st.header("🎥 Faceless Video Production Assistant")

st.write(
    "Turn your finished YouTube script into a detailed, "
    "scene-by-scene video production guide."
)

production_script = st.text_area(
    "Paste your complete YouTube script",
    height=300,
    placeholder="Paste your finished YouTube narration here..."
)

production_style = st.selectbox(
    "Choose your visual style",
    [
        "Documentary and cinematic",
        "Modern motion graphics",
        "Stock-footage based",
        "Minimalist educational",
        "Mixed visuals"
    ]
)

editing_app = st.selectbox(
    "Choose your editing software",
    [
        "CapCut",
        "DaVinci Resolve",
        "Adobe Premiere Pro",
        "Any editor"
    ]
)

if st.button("🎬 Build Video Production Plan"):

    if production_script.strip():

        production_prompt = f"""
Act as a senior faceless YouTube video producer,
professional storyboard artist, visual researcher
and experienced video editor.

Your task is to transform the supplied YouTube script
into a complete, practical video production blueprint.

SCRIPT:
{production_script}

VISUAL STYLE:
{production_style}

EDITING SOFTWARE:
{editing_app}

IMPORTANT SCRIPT RULES:
- Use the supplied script as your source.
- Preserve the exact narration wording.
- Do not rewrite, shorten or invent narration.
- Do not introduce new factual claims.
- Divide the script into logical scenes.
- Estimate the total runtime using approximately
  130–150 spoken words per minute.
- Do not artificially stretch the video.
- Make every visual recommendation relevant to
  the narration being spoken.

CREATE THE FOLLOWING:

1. VIDEO OVERVIEW
Explain the video's visual direction, pacing,
atmosphere and overall production approach.

2. SCENE-BY-SCENE STORYBOARD

For every scene, provide:

- Scene number and title.
- Estimated start time and duration.
- Exact narration segment copied from the script.
- Detailed visual description.
- Recommended stock footage.
- Specific stock-footage search phrases.
- AI image-generation prompt where useful.
- On-screen text and captions.
- Camera movement or visual animation.
- Recommended transitions.
- Background music and sound effects.
- Practical editing instructions.

3. VISUAL ASSET CHECKLIST

List the footage, images, icons, graphics,
backgrounds and other assets needed.

Group them by scene.

4. MUSIC AND SOUND DESIGN

Recommend:
- Background music style.
- Where music should change.
- Important sound effects.
- Where silence or reduced music would
  improve the storytelling.

Do not recommend copyrighted music without
proper licensing.

5. EDITING WORKFLOW

Give beginner-friendly, step-by-step instructions
for assembling the video in {editing_app}.

Explain:
- Importing footage.
- Arranging scenes.
- Adding narration.
- Adding captions.
- Adding transitions.
- Adding music and sound effects.
- Adjusting timing.
- Exporting the finished video.

Make the instructions practical and easy to follow.

6. PRODUCTION CHECKLIST

Create a checklist covering everything needed
before, during and after editing.

7. FINAL QUALITY CONTROL

Explain how to check:
- Narration and visuals synchronization.
- Audio quality.
- Caption accuracy.
- Scene continuity.
- Pacing.
- Video resolution.
- Copyright and licensing.

OUTPUT REQUIREMENTS:
- Be detailed and professional.
- Organize everything with clear headings.
- Use tables where they improve readability.
- Make recommendations realistic for a beginner.
- Avoid vague suggestions such as "add relevant footage."
- Give specific visual ideas and search phrases.
- Keep the narration faithful to the supplied script.
- Make the final production plan usable without
  requiring the user to hire a professional editor.

If the script is too short or too long for the
estimated runtime, explain that clearly.
"""

        try:
            with st.spinner(
                "Creating your scene-by-scene production plan..."
            ):

                production_result = ask_gemini(
                    production_prompt
                )

            st.success(
                "Your video production plan is ready!"
            )

            st.markdown(production_result)

            st.download_button(
                "📥 Download Production Plan",
                data=production_result,
                file_name="faceless_video_production_plan.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(
                f"Production plan error: {e}"
            )

    else:
        st.warning(
            "Please paste your YouTube script first."
        )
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