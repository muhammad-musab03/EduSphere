import streamlit as st
from ui import apply_theme, page_header, ai_setup_notice, show_error
from database import create_tables
from student_service import get_all_students, get_results
from attendance_service import get_attendance_summary
from llm import is_api_key_set, get_llm
from langchain_core.prompts import ChatPromptTemplate

st.set_page_config(page_title="Class Progress", page_icon="📈", layout="wide")
apply_theme(); create_tables()
page_header("Class Progress", "Review marks and attendance to see where students may need support.", "📈")
students=get_all_students(); results=get_results(); attendance=get_attendance_summary()
if students.empty:
    st.info("Add students and academic records to unlock analytics."); st.stop()
col1,col2,col3=st.columns(3)
avg=float(results["percentage"].mean()) if not results.empty else 0
att_avg=float(attendance["attendance_%"].mean()) if not attendance.empty else 0
low=int(((attendance["total_days"]>0) & (attendance["attendance_%"]<75)).sum()) if not attendance.empty else 0
col1.metric("Class average", f"{avg:.1f}%"); col2.metric("Average attendance", f"{att_avg:.1f}%"); col3.metric("Below 75% attendance", low)
left,right=st.columns(2)
with left:
    st.subheader("Subject-wise performance")
    if not results.empty: st.bar_chart(results.groupby("subject")["percentage"].mean())
    else: st.info("No marks have been recorded yet.")
with right:
    st.subheader("Attendance by student")
    if not attendance.empty: st.bar_chart(attendance.set_index("name")["attendance_%"])
    else: st.info("No attendance records yet.")
st.subheader("Student overview")
merged=students.merge(attendance[["roll_no","attendance_%"]],on="roll_no",how="left")
if not results.empty:
    scores=results.groupby("roll_no",as_index=False)["percentage"].mean().rename(columns={"percentage":"average_marks_%"})
    merged=merged.merge(scores,on="roll_no",how="left")
else: merged["average_marks_%"]=0
merged[["attendance_%","average_marks_%"]]=merged[["attendance_%","average_marks_%"]].fillna(0)
st.dataframe(merged,hide_index=True,use_container_width=True)
if not is_api_key_set():
    ai_setup_notice()
if st.button("Prepare class insights",type="primary",disabled=not is_api_key_set()):
    summary=merged.to_string(index=False)
    prompt=ChatPromptTemplate.from_messages([("system","You are an educational data analyst. Use only the supplied class data. Do not invent facts. Give supportive, practical teaching recommendations; avoid labeling students."),("human","Analyze this class data and provide: class strengths, students who may need support (with evidence), and 5 practical next steps.\n\n{data}")])
    with st.spinner("Analyzing class records..."):
        try: st.markdown((prompt|get_llm()).invoke({"data":summary}).content)
        except Exception as error: show_error("Class insights are not available right now. Please try again.", error)
