import sqlite3

import streamlit as st
from ui import apply_theme, page_header, show_error

import student_service
from database import create_tables

st.set_page_config(page_title="Student Records", page_icon="👩‍🎓", layout="wide")
apply_theme()
create_tables()
page_header("Student Records", "Add your students, keep class details and enter subject marks.", "👩‍🎓")

tab_list, tab_add, tab_import, tab_results = st.tabs(
    ["📋 Student list", "➕ Add student", "📥 Import class list", "📝 Enter marks"]
)

# ---------- 1. List all students -------------------------------------------
with tab_list:
    students = student_service.get_all_students()
    if students.empty:
        st.info("No students yet. Add one or import a CSV.")
    else:
        st.dataframe(students, hide_index=True, use_container_width=True)

        to_delete = st.selectbox("Select a student to remove", [""] + students["roll_no"].tolist())
        if to_delete and st.button("Remove selected student", type="secondary"):
            st.session_state.student_to_delete = to_delete
        if st.session_state.get("student_to_delete"):
            st.warning("Removing a student also removes their attendance, marks and quiz attempts.")
            confirm_col, cancel_col = st.columns(2)
            if confirm_col.button("Confirm removal", type="primary"):
                student_service.delete_student(st.session_state.student_to_delete)
                st.session_state.student_to_delete = ""
                st.success("Student and linked records removed.")
                st.rerun()
            if cancel_col.button("Cancel removal"):
                st.session_state.student_to_delete = ""
                st.rerun()

# ---------- 2. Add one student ---------------------------------------------
with tab_add:
    with st.form("add_student", clear_on_submit=True):
        roll_no = st.text_input("Roll number", placeholder="R009")
        name = st.text_input("Full name")
        class_name = st.text_input("Class / Section / Semester", value="Class 8 - A")
        email = st.text_input("Email (optional)")

        if st.form_submit_button("Save student"):
            if not roll_no.strip() or not name.strip():
                st.error("Roll number and name are required.")
            else:
                try:
                    student_service.add_student(roll_no, name, class_name, email)
                    st.success(f"Added {name}")
                except sqlite3.IntegrityError:  # PRIMARY KEY stops duplicates
                    st.error(f"Roll number {roll_no} already exists.")

# ---------- 3. Import many students from a CSV -----------------------------
with tab_import:
    st.caption("You can prepare your class list in Excel and save it as a CSV file. Use the template below if needed.")
    st.download_button("Download class list template", "roll_no,name,class_name,email\nR001,Ali Raza,Class 8 - A,\n", "class_list_template.csv", "text/csv")
    csv_file = st.file_uploader("Upload CSV", type="csv")

    if csv_file and st.button("Import"):
        try:
            added = student_service.import_students_from_csv(csv_file)
            st.success(f"Imported {added} new students.")
        except ValueError as error:
            show_error("We could not import this file. Please check that it is a valid class list CSV.", error)

# ---------- 4. Marks --------------------------------------------------------
with tab_results:
    students = student_service.get_all_students()
    if students.empty:
        st.info("Add students first.")
    else:
        with st.form("add_result", clear_on_submit=True):
            col1, col2, col3, col4 = st.columns(4)
            student = col1.selectbox("Student", students["roll_no"] + " - " + students["name"])
            subject = col2.text_input("Subject", value="Math")
            marks = col3.number_input("Marks", min_value=0.0, value=50.0)
            total = col4.number_input("Total marks", min_value=1.0, value=100.0)

            if st.form_submit_button("Save marks"):
                if marks > total:
                    st.error("Marks cannot be more than total marks.")
                else:
                    roll_no = student.split(" - ")[0]  # "R001 - Ali Raza" -> "R001"
                    student_service.add_result(roll_no, subject, marks, total)
                    st.success("Saved.")

        results = student_service.get_results()
        if not results.empty:
            st.dataframe(results, hide_index=True)
            st.write("**Average percentage of each student**")
            st.bar_chart(results.groupby("name")["percentage"].mean())
