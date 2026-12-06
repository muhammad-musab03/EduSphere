import streamlit as st
from ui import apply_theme, page_header, ai_setup_notice, show_error

import config
import notes_service
from database import create_tables
from llm import is_api_key_set

st.set_page_config(page_title="Class Notes", page_icon="📚", layout="wide")
apply_theme()
create_tables()
page_header("Class Notes", "Upload your teaching material once and use it for questions, quizzes and lesson planning.", "📚")
st.caption("PDF, TXT and Markdown files are supported. Your uploaded notes stay available to the teaching tools in this app.")

# ---------- 1. Add notes (LOAD -> SPLIT -> EMBED -> STORE) -------------------
uploaded_files = st.file_uploader("Upload notes (PDF, TXT or MD)", type=["pdf", "txt", "md"],
                                  accept_multiple_files=True)

col1, col2 = st.columns(2)
add_clicked = col1.button("Add to notes", type="primary", disabled=not uploaded_files)
sample_clicked = col2.button("Use sample notes (Photosynthesis)")

if add_clicked or sample_clicked:
    if sample_clicked:
        files = [(config.SAMPLE_NOTES_FILE.name, config.SAMPLE_NOTES_FILE.read_bytes())]
    else:
        files = [(file.name, file.getvalue()) for file in uploaded_files]

    for file_name, file_bytes in files:
        try:
            notes_service.add_note_file(file_name, file_bytes)
        except Exception as error:
            show_error(f"We could not read {file_name}. Please check that it is a valid PDF, TXT or MD file.", error)

    with st.spinner("Preparing your notes. The first upload may take a little longer..."):
        chunks = notes_service.build_index()
    if chunks:
        st.success("Your notes are ready to use.")

note_files = notes_service.list_note_files()
st.write("**Notes added:**", ", ".join(note_files) if note_files else "none yet")
if note_files:
    if st.button("Delete all notes", type="secondary"):
        st.session_state.confirm_delete_notes = True
    if st.session_state.get("confirm_delete_notes"):
        st.warning("This removes all uploaded notes and the search index. This cannot be undone.")
        confirm_col, cancel_col = st.columns(2)
        if confirm_col.button("Yes, delete all notes", type="primary"):
            notes_service.delete_all_notes()
            st.session_state.confirm_delete_notes = False
            st.rerun()
        if cancel_col.button("Cancel"):
            st.session_state.confirm_delete_notes = False
            st.rerun()

st.divider()

# ---------- 2. Ask the notes (RETRIEVE -> GENERATE) -------------------------
st.subheader("Ask a question about your notes")

if not is_api_key_set():
    ai_setup_notice()
    st.stop()

question = st.text_input("Question", placeholder="What are the raw materials of photosynthesis?")

if st.button("Ask", disabled=not question.strip()):
    with st.spinner("Searching the notes and thinking..."):
        try:
            answer, chunks = notes_service.answer_from_notes(question)
        except Exception as error:
            show_error("We could not answer from your notes right now. Please try again.", error)
            st.stop()
    st.markdown(answer)

    # Optional: show which parts of the uploaded notes supported the answer
    with st.expander("📎 View the note extracts used for this answer"):
        for number, chunk in enumerate(chunks, start=1):
            st.markdown(f"**Note {number}** — {chunk.metadata['source']}")
            st.text(chunk.page_content)
