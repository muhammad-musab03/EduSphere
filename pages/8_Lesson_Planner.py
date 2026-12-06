import streamlit as st
from ui import apply_theme, page_header, ai_setup_notice, show_error
from database import create_tables
from llm import is_api_key_set, get_llm
from notes_service import notes_ready, search_notes, chunks_to_text
from langchain_core.prompts import ChatPromptTemplate
from pdf_service import markdown_to_pdf

st.set_page_config(page_title="Lesson Planner", page_icon="🗓️", layout="wide")
apply_theme(); create_tables()
page_header("Lesson Planner", "Prepare a simple lesson plan with timings, activities and homework.", "🗓️")
with st.form("lesson_plan_form"):
    c1,c2=st.columns(2)
    topic=c1.text_input("Lesson topic",placeholder="Fractions and equivalent fractions")
    grade=c2.text_input("Class / Grade / Semester",value="Class 8")
    c3,c4,c5=st.columns(3)
    duration=c3.selectbox("Duration",[30,40,45,60,80],index=2,format_func=lambda x:f"{x} minutes")
    subject=c4.text_input("Subject",value="Science")
    level=c5.selectbox("Learning level",["Beginner","Intermediate","Advanced"])
    language=st.selectbox("Lesson plan language",["English","Urdu","Roman Urdu"])
    use_notes=st.checkbox("Use my uploaded class notes",value=notes_ready(),disabled=not notes_ready())
    submitted=st.form_submit_button("✨ Create lesson plan",type="primary")
if submitted:
    if not topic.strip(): st.warning("Enter a lesson topic first.")
    elif not is_api_key_set(): ai_setup_notice()
    else:
        notes=chunks_to_text(search_notes(topic)) if use_notes else "No class notes supplied."
        prompt=ChatPromptTemplate.from_messages([("system","You are an experienced school and college educator working with diverse learners around the world. Create practical, age-appropriate lesson plans. "
        "Use clear Markdown headings and timings. Write the complete lesson plan in {language}."),("human","Create a {duration}-minute {subject} lesson for {grade} at {level} level on {topic}. Include: learning objectives, required materials, warm-up, step-by-step teaching activities with timings, formative assessment, differentiation/support, homework and exit ticket. Use these notes where relevant:\n{notes}")])
        with st.spinner("Designing your lesson..."):
            try: st.session_state.lesson_plan=(prompt|get_llm()).invoke({"duration":duration,"subject":subject,"grade":grade,"level":level,"topic":topic,"notes":notes,"language":language}).content
            except Exception as error: show_error("The lesson plan could not be prepared right now. Please try again.", error)
if st.session_state.get("lesson_plan"):
    st.markdown(st.session_state.lesson_plan)
    st.download_button("📄 Download lesson plan · PDF",markdown_to_pdf(st.session_state.lesson_plan,"Lesson Plan"),"lesson_plan.pdf",mime="application/pdf")
    st.download_button("⬇️ Download lesson plan · Markdown",st.session_state.lesson_plan,"lesson_plan.md",mime="text/markdown")
