"""
app.py
-------
Streamlit front-end for the Week 1 AI Agent project.
Styled to match the "AI AGENT" dashboard mockup:
navy sidebar, purple/teal pill buttons, centered title,
white canvas background with black body text.

Run with: streamlit run app.py
"""
import streamlit as st
from dotenv import load_dotenv
from agent import build_agent

load_dotenv()  # loads OPENAI_API_KEY from a local .env file if present

st.set_page_config(
    page_title="AlgoHub Week 1 - AI Agent",
    layout="centered"
)

# ----------------------------------------------------------------------
# Custom CSS to match the mockup: navy sidebar, purple/teal pill
# buttons, white background, black body text, muted "ASK ANYTHING" input bar.
# ----------------------------------------------------------------------
st.markdown(
    """
    <style>
    :root{
        --navy:      #0d1b5c;
        --purple:    #4b3bc4;
        --teal:      #1f6f8b;
        --ask-blue:  #7fa8b9;
        --bg-main:   #ffffff;
    }

    /* ---------- Full Canvas Background Overrides ---------- */
    .stApp, 
    [data-testid="stHeader"], 
    [data-testid="stBottom"],
    [data-testid="stBottomBlockContainer"],
    div[data-testid="stDecoration"] {
        background-color: var(--bg-main) !important;
        background: var(--bg-main) !important;
    }

    /* Completely hide default menu header rules */
    #MainMenu, footer, header {
        visibility: hidden !important;
        display: none !important;
    }

    /* ---------- Sidebar ---------- */
    section[data-testid="stSidebar"]{
        background-color: var(--navy);
    }
    section[data-testid="stSidebar"] *{
        color: #ffffff !important;
    }
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3{
        font-weight: 800;
    }

    /* Sidebar quick-action buttons -> alternating purple/teal pills */
    section[data-testid="stSidebar"] .stButton button{
        width: 100%;
        border: none;
        border-radius: 30px;
        padding: 0.9rem 1.2rem;
        font-weight: 700;
        font-size: 0.95rem;
        margin-bottom: 12px;
        text-align: left;
        box-shadow: 0 2px 4px rgba(0,0,0,0.15);
        transition: transform 0.08s ease-in-out;
    }
    section[data-testid="stSidebar"] .stButton button:hover{
        transform: translateY(-1px);
    }
    /* Alternate colors: 1st & 3rd purple, 2nd teal (matches mockup) */
    section[data-testid="stSidebar"] .stButton:nth-of-type(1) button{
        background-color: var(--purple);
    }
    section[data-testid="stSidebar"] .stButton:nth-of-type(2) button{
        background-color: var(--teal);
    }
    section[data-testid="stSidebar"] .stButton:nth-of-type(3) button{
        background-color: var(--purple);
    }
    /* "Clear conversation" button -> light rounded pill like mockup's "Clear" */
    section[data-testid="stSidebar"] .stButton:nth-of-type(4) button{
        background-color: #3ec6e0;
        color: #0d1b5c !important;
        border-radius: 30px;
        text-align: center;
    }

    /* ---------- Main title block ---------- */
    h1{
        color: var(--purple) !important;
        font-weight: 900 !important;
        text-align: center;
        letter-spacing: 1px;
    }
    .stCaption, [data-testid="stCaptionContainer"]{
        text-align: center;
        color: #444444 !important;
    }

    /* ---------- Chat messages as rounded pill bubbles ---------- */
    [data-testid="stChatMessage"]{
        border-radius: 30px;
        padding: 0.9rem 1.4rem;
        margin-bottom: 12px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.12);
    }
    
    /* Ensure text within the layout workspace defaults to black */
    [data-testid="stChatMessage"] p, [data-testid="stChatMessage"] div {
        color: #000000 !important;
    }
    
    /* Set chat bubbles to crisp white background so black text is clear */
    [data-testid="stChatMessage"]:has(img[alt="user"]),
    [data-testid="stChatMessageAvatarUser"],
    [data-testid="stChatMessage"]:has(img[alt="assistant"]) {
        background-color: #f1f5f9 !important;
        border: 1px solid #e2e8f0;
    }

    /* ---------- Chat input styled like "ASK ANYTHING" pill ---------- */
    [data-testid="stChatInput"]{
        background-color: var(--ask-blue) !important;
        border-radius: 30px !important;
        border: none !important;
    }
    [data-testid="stChatInput"] textarea{
        color: #ffffff !important;
        font-weight: 700 !important;
        background-color: transparent !important;
    }
    [data-testid="stChatInput"] textarea::placeholder{
        color: #eef3f5 !important;
        opacity: 1 !important;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# Header
# ----------------------------------------------------------------------
st.title("AI AGENT")
st.caption(
    "Can perform calculations, weather lookups and search "
    "for latest AI trends*"
)
st.caption("AlgoHub AI Agents & Automation Internship — Week 1 Project")

with st.sidebar:
    st.markdown("### ← Dashboard")
    st.write("")  # spacing

    st.write("QUICK ACTIONS!")
    quick_action = None
    # Clean, natural language phrases optimized to trigger exactly one tool call
    if st.button("Calculator", use_container_width=True):
        quick_action = "Calculate 45 times 20"
    if st.button("Weather", use_container_width=True):
        quick_action = "What is the weather in Karachi right now?"
    if st.button("AI Agents", use_container_width=True):
        quick_action = "What is the latest news about AI agents?"

    st.write("")
    st.write("")
    if st.button("Clear", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    # Rerun logic to process the sidebar click instantly
    if quick_action:
        st.session_state.pending_input = quick_action
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize the agent once and cache it
@st.cache_resource
def get_agent():
    return build_agent()

try:
    agent_executor = get_agent()
    agent_ready = True
except EnvironmentError as e:
    agent_ready = False
    st.error(str(e))

# Render existing chat history
for msg in st.session_state.messages:
    avatar = "user" if msg["role"] == "user" else "assistant"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# Chat input loop
if agent_ready:
    typed_input = st.chat_input("ASK ANYTHING")
    user_input = st.session_state.pop("pending_input", None) or typed_input
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user", avatar="user"):
            st.markdown(user_input)
        with st.chat_message("assistant", avatar="assistant"):
            with st.spinner("Thinking..."):
                try:
                    result = agent_executor.invoke(
                        {"messages": [{"role": "user", "content": user_input}]}
                    )
                    raw_content = result["messages"][-1].content

                    # Safe validation check to strip LangChain/Gemini content containers
                    if isinstance(raw_content, list) and len(raw_content) > 0:
                        response = raw_content[0].get('text', str(raw_content[0]))
                    elif isinstance(raw_content, dict):
                        response = raw_content.get('text', str(raw_content))
                    else:
                        response = str(raw_content)

                except Exception as e:
                    response = f"Something went wrong: {e}"

                st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})