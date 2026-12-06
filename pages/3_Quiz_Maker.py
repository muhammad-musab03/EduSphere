import streamlit as st
from ui import apply_theme, page_header, ai_setup_notice, show_error

from database import create_tables
from llm import is_api_key_set
from notes_service import notes_ready
from quiz_service import correct_option, generate_quiz, quiz_to_text
from pdf_service import quiz_to_pdf
from student_service import get_all_students
from quiz_attempt_service import save_quiz_attempt, get_quiz_attempts

st.set_page_config(page_title="Quiz Maker", page_icon="❓", layout="wide")
apply_theme()
create_tables()
page_header("Quiz Maker", "Prepare a short classroom quiz by entering a topic and class.", "📝")

if not is_api_key_set():
    ai_setup_notice()
    st.stop()

# ---------- 1. The form -----------------------------------------------------
with st.form("quiz_form"):
    topic = st.text_input("Topic", placeholder="Photosynthesis")
    col1, col2, col3 = st.columns(3)
    num_questions = col1.slider("Questions", 3, 10, 5)
    difficulty = col2.selectbox("Difficulty", ["easy", "medium", "hard"], index=1)
    grade = col3.text_input("Class / Grade / Semester", value="Class 8")
    language = st.selectbox("Quiz language", ["English", "Urdu", "Roman Urdu"])
    # NEW in Phase 3: use the teacher's notes (RAG)
    use_notes = st.checkbox("Use my uploaded class notes", value=notes_ready(), disabled=not notes_ready(),
                            help="Upload your notes from the Class Notes page first.")
    submitted = st.form_submit_button("Generate quiz", type="primary")

if submitted:
    if not topic.strip():
        st.warning("Please type a topic.")
    else:
        with st.spinner("The AI is writing questions..."):
            try:
                # session_state keeps the quiz when the page reruns (e.g. on a click)
                st.session_state.quiz = generate_quiz(topic, num_questions, difficulty, grade, use_notes, language)
                st.session_state.quiz_run_id = st.session_state.get("quiz_run_id", 0) + 1
            except Exception as error:
                show_error("The quiz could not be prepared right now. Please try again in a moment.", error)

# ---------- 2. Show the quiz ------------------------------------------------
quiz = st.session_state.get("quiz")
if quiz:
    st.subheader(quiz.title)
    teacher_view = st.toggle("Teacher view (show answers)")
    student_df = get_all_students()
    selected_roll = None
    if not student_df.empty and not teacher_view:
        selected_student = st.selectbox("Student attempting this quiz", [f"{r.roll_no} · {r['name']}" for _, r in student_df.iterrows()])
        selected_roll = selected_student.split(" · ", 1)[0]

    selected_answers = []
    for number, q in enumerate(quiz.questions, start=1):
        st.markdown(f"**Q{number}. {q.question}**")
        choice = st.radio("Choose", q.options, key=f"quiz_{st.session_state.get('quiz_run_id', 0)}_{number}", index=None,
                          label_visibility="collapsed")
        selected_answers.append(choice)
        right = correct_option(q)

        if teacher_view:
            st.success(f"Answer: {right} — {q.explanation}")
        elif choice == right:
            st.success("Correct! 🎉")
        elif choice:
            st.error("Not quite. Try again!")

    if selected_roll and not teacher_view:
        if st.button("Submit quiz and save result", type="primary"):
            score = sum(1 for q, answer in zip(quiz.questions, selected_answers) if answer == correct_option(q))
            save_quiz_attempt(selected_roll, quiz.title, score, len(quiz.questions))
            st.success(f"Quiz submitted. Score: {score}/{len(quiz.questions)} ({score/len(quiz.questions)*100:.1f}%). Result saved.")
    with st.expander("📊 Saved quiz attempts"):
        attempts = get_quiz_attempts()
        if attempts.empty: st.caption("No submitted attempts yet.")
        else: st.dataframe(attempts, hide_index=True, use_container_width=True)

    col1, col2 = st.columns(2)
    col1.download_button("⬇️ Student copy · TXT", quiz_to_text(quiz, with_answers=False), "quiz.txt", mime="text/plain")
    col2.download_button("⬇️ With answers · TXT", quiz_to_text(quiz, with_answers=True), "quiz_answers.txt", mime="text/plain")
    pdf1, pdf2 = st.columns(2)
    pdf1.download_button("📄 Download student quiz · PDF", quiz_to_pdf(quiz, with_answers=False), "student_quiz.pdf", mime="application/pdf", use_container_width=True)
    pdf2.download_button("📄 Download answer key · PDF", quiz_to_pdf(quiz, with_answers=True), "quiz_answer_key.pdf", mime="application/pdf", use_container_width=True)
