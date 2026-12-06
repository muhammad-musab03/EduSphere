import streamlit as st
from ui import apply_theme, page_header
from database import create_tables
from student_service import get_all_students, get_results, find_student
from attendance_service import get_attendance_summary
from pdf_service import report_card_to_pdf

st.set_page_config(page_title="Student Report Cards", page_icon="📑", layout="wide")
apply_theme(); create_tables()
page_header("Student Report Cards", "Choose a student and download a printable report with marks and attendance.", "📑")
students=get_all_students()
if students.empty: st.info("Add students first."); st.stop()
choices={f"{r.roll_no} · {r['name']}":r.roll_no for _,r in students.iterrows()}
selected=st.selectbox("Select student",list(choices))
roll=choices[selected]; student=find_student(roll)
results=get_results(roll)
summary=get_attendance_summary(); match=summary[summary["roll_no"]==roll]
attendance=match.iloc[0].to_dict() if not match.empty else None
c1,c2,c3=st.columns(3)
avg=float(results["percentage"].mean()) if not results.empty else 0
c1.metric("Subjects recorded",len(results)); c2.metric("Average marks",f"{avg:.1f}%"); c3.metric("Attendance",f"{float(attendance.get('attendance_%',0)):.1f}%" if attendance else "No data")
st.subheader("Academic results")
if results.empty: st.info("No marks recorded for this student yet.")
else: st.dataframe(results[["subject","marks","total_marks","percentage"]],hide_index=True,use_container_width=True)
st.download_button("📄 Download student report card · PDF",report_card_to_pdf(student,results,attendance),f"{roll}_report_card.pdf",mime="application/pdf",type="primary",use_container_width=True)
