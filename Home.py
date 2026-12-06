from datetime import date
import streamlit as st
from attendance_service import get_attendance_by_date
from database import create_tables
from llm import is_api_key_set
from notes_service import list_note_files
from sample_data import load_sample_data
from student_service import get_all_students, get_results
from ui import apply_theme, home_header

st.set_page_config(page_title="EduSphere", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")
apply_theme()
create_tables()
home_header()

students = get_all_students()
today = get_attendance_by_date(date.today().isoformat())
results = get_results()
present = int((today["status"] == "Present").sum()) if not today.empty else 0
absent = int((today["status"] == "Absent").sum()) if not today.empty else 0
marked = int(today["status"].isin(["Present", "Absent", "Leave"]).sum()) if not today.empty else 0

st.markdown('<div class="section-kicker">Your workspace at a glance</div>', unsafe_allow_html=True)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total students", len(students))
c2.metric("Present today", present)
c3.metric("Absent today", absent)
c4.metric("Class notes", len(list_note_files()))

st.subheader("Start your day")
st.caption("Choose a task below. You do not need to know anything about AI or coding to use the basic school tools.")
a, b, c = st.columns(3)
with a:
    st.markdown('<div class="step-card"><div class="step-number">1</div><b>Manage students</b><p class="muted-note">Add your class list and keep student details in one place.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/1_Student_Records.py", label="Open student records", icon="👩‍🎓", use_container_width=True)
with b:
    st.markdown("""<div class="step-card"><div class="step-number">2</div><b>Take attendance</b><p class="muted-note">Mark Present, Absent or Leave for today's class.</p></div>""", unsafe_allow_html=True)
    st.page_link("pages/2_Daily_Attendance.py", label="Open attendance", icon="✅", use_container_width=True)
with c:
    st.markdown('<div class="step-card"><div class="step-number">3</div><b>Record marks</b><p class="muted-note">Save subject marks and review class progress.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/1_Student_Records.py", label="Add or view marks", icon="📝", use_container_width=True)

st.divider()
left, right = st.columns([1.35, 1])
with left:
    st.subheader("Class performance")
    if not results.empty:
        summary = results.groupby("name", as_index=False)["percentage"].mean().sort_values("percentage", ascending=False)
        st.bar_chart(summary.set_index("name")["percentage"], height=260)
    else:
        st.info("No marks saved yet. Add marks from Student Records to see class performance here.")
with right:
    st.subheader("Today's attendance")
    if len(students):
        progress_pct = round(min(marked / len(students), 1.0) * 100) if len(students) else 0
        st.markdown(f'<div class="circular-progress" style="--progress:{progress_pct}%"><span>{progress_pct}%</span></div><div class="circle-caption">{marked} of {len(students)} marked</div>', unsafe_allow_html=True)
        st.write(f"**{present}** present · **{absent}** absent · **{max(len(students)-marked, 0)}** not marked")
    else:
        st.info("Add your students first to start taking attendance.")
    st.subheader("AI teaching tools")
    if is_api_key_set():
        st.markdown('<span class="status-pill">● Ready to use</span>', unsafe_allow_html=True)
        st.caption("Quiz, assignment, lesson planning and class-notes assistant are available.")
    else:
        st.markdown('<span class="status-pill off">● Not set up yet</span>', unsafe_allow_html=True)
        st.caption("Your normal school tools are ready. Ask the app administrator to enable AI tools.")

st.divider()
st.subheader("Teaching tools")
x1, x2, x3 = st.columns(3)
with x1:
    st.markdown('<div class="home-card"><h4>📚 Class notes</h4><p>Upload PDF or text notes and ask questions from your material.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/5_Class_Notes.py", label="Open class notes", use_container_width=True)
with x2:
    st.markdown('<div class="home-card"><h4>🧾 Quiz & assignments</h4><p>Prepare classroom questions and homework with AI support.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/3_Quiz_Maker.py", label="Create a quiz", use_container_width=True)
with x3:
    st.markdown('<div class="home-card"><h4>📊 Reports</h4><p>Review attendance, class progress and student report cards.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/7_Class_Progress.py", label="View class reports", use_container_width=True)

x4, x5, x6 = st.columns(3)
with x4:
    st.markdown('<div class="home-card"><h4>📘 Homework maker</h4><p>Prepare worksheets, homework, essays and class projects.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/4_Assignment_Maker.py", label="Create an assignment", use_container_width=True)
with x5:
    st.markdown('<div class="home-card"><h4>🗓️ Lesson planner</h4><p>Build a lesson with objectives, activities and homework.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/8_Lesson_Planner.py", label="Plan a lesson", use_container_width=True)
with x6:
    st.markdown('<div class="home-card"><h4>🤖 Teacher help desk</h4><p>Ask questions about your class in everyday language.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/6_Teacher_Help_Desk.py", label="Ask the assistant", use_container_width=True)

with st.expander("Try the app with sample class data"):
    st.write("This adds 8 example students so you can explore the app. Your existing records will not be overwritten.")
    if st.button("Load sample class data", type="primary"):
        added = load_sample_data()
        if added:
            st.success(f"Added {added} sample students and their records.")
            st.rerun()
        st.info("Sample students are already present.")
