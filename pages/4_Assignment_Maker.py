import streamlit as st
from ui import apply_theme, page_header, ai_setup_notice, show_error

from assignment_service import ASSIGNMENT_TYPES, generate_assignment
from database import create_tables
from llm import is_api_key_set
from notes_service import notes_ready
from pdf_service import markdown_to_pdf

st.set_page_config(page_title="Assignment Maker", page_icon="📝", layout="wide")
apply_theme()
create_tables()
page_header("Homework & Assignment Maker", "Create clear classwork or homework from a topic in a few steps.", "📘")

if not is_api_key_set():
    ai_setup_notice()
    st.stop()

# ---------- 1. The form -----------------------------------------------------
with st.form("assignment_form"):
    topic = st.text_input("Topic", placeholder="Factors affecting photosynthesis")
    col1, col2, col3 = st.columns(3)
    assignment_type = col1.selectbox("Type", ASSIGNMENT_TYPES)
    grade = col2.text_input("Class / Grade / Semester", value="Class 8")
    num_tasks = col3.slider("Tasks", 1, 10, 5)
    language = st.selectbox("Assignment language", ["English", "Urdu", "Roman Urdu"])
    instructions = st.text_area("Extra instructions (optional)",
                                placeholder="Include one real-life example question")
    # NEW in Phase 3: use the teacher's notes (RAG)
    use_notes = st.checkbox("Use my uploaded class notes", value=notes_ready(), disabled=not notes_ready(),
                            help="Upload your notes from the Class Notes page first.")
    submitted = st.form_submit_button("Generate assignment", type="primary")

if submitted:
    if not topic.strip():
        st.warning("Please type a topic.")
    else:
        with st.spinner("The AI is writing the assignment..."):
            try:
                st.session_state.assignment = generate_assignment(
                    topic, assignment_type, grade, num_tasks, instructions, use_notes, language
                )
            except Exception as error:
                show_error("The assignment could not be prepared right now. Please try again in a moment.", error)

# ---------- 2. Show the assignment ------------------------------------------
assignment = st.session_state.get("assignment")
if assignment:
    st.markdown(assignment)
    dl1, dl2 = st.columns(2)
    dl1.download_button("⬇️ Download · Markdown", assignment, "assignment.md", mime="text/markdown", use_container_width=True)
    dl2.download_button("📄 Download · PDF", markdown_to_pdf(assignment, title=f"{topic.strip()} Assignment"), "assignment.pdf", mime="application/pdf", use_container_width=True)
