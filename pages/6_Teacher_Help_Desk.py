import streamlit as st
from ui import apply_theme, page_header, ai_setup_notice, show_error

from agent_service import ask_agent
from database import create_tables
from llm import is_api_key_set

st.set_page_config(page_title="Teacher Help Desk", page_icon="🤖", layout="wide")
apply_theme()
create_tables()
page_header("Teacher Help Desk", "Ask everyday questions about your class in simple language.", "🤖")
st.caption("You can ask about attendance, student marks and your uploaded class notes. Keep requests short and clear.")

if not is_api_key_set():
    ai_setup_notice()
    st.stop()

EXAMPLES = [
    "Who is absent today?",
    "Show the attendance report for my class.",
    "Show marks for student R001.",
    "Which students need help with attendance?",
    "What do my notes say about photosynthesis?",
    "Give me a short revision plan for tomorrow.",
]

# The chat history lives in session_state so it survives page reruns
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.expander("See example questions"):
    for example in EXAMPLES:
        st.markdown(f"- {example}")

if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()

# 1. Show the old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 2. A new message from the teacher
if prompt := st.chat_input("Ask a question about your class..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking and using tools..."):
            try:
                reply = ask_agent(st.session_state.messages)
            except Exception as error:
                show_error("I could not complete that request. Please try again in a moment.", error)
                reply = "I could not complete that request just now. Please try again in a moment."
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
