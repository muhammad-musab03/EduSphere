from datetime import date

import streamlit as st
from ui import apply_theme, page_header, show_error

import attendance_service
import config
from database import create_tables

st.set_page_config(page_title="Daily Attendance", page_icon="✅", layout="wide")
apply_theme()
create_tables()
page_header("Daily Attendance", "Choose the date, mark each student and save the class attendance.", "✅")

tab_mark, tab_report = st.tabs(["✏️ Take attendance", "📊 Attendance report"])

# ---------- 1. Mark attendance ---------------------------------------------
with tab_mark:
    selected_date = st.date_input("Date", value=date.today()).isoformat()
    sheet = attendance_service.get_attendance_by_date(selected_date)

    if sheet.empty:
        st.info("No students yet. Add students first.")
    else:
        # data_editor = a table the teacher can edit, like Excel
        st.caption("Select Present, Absent or Leave for each student, then save the register.")
        edited = st.data_editor(
            sheet,
            hide_index=True,
            disabled=["roll_no", "name"],  # only the status column can change
            column_config={
                "status": st.column_config.SelectboxColumn(
                    "Status", options=["Not marked"] + config.ATTENDANCE_STATUSES, required=True
                )
            },
            key=f"sheet_{selected_date}",
        )

        if st.button("Save attendance", type="primary"):
            statuses = {
                row.roll_no: row.status
                for row in edited.itertuples(index=False)
                if row.status in config.ATTENDANCE_STATUSES
            }
            try:
                attendance_service.mark_class_attendance(statuses, selected_date)
                st.success(f"Attendance saved for {len(statuses)} students on {selected_date}.")
                st.rerun()
            except Exception as error:
                show_error("Attendance could not be saved. Please check the selected statuses and try again.", error)

# ---------- 2. Report -------------------------------------------------------
with tab_report:
    summary = attendance_service.get_attendance_summary()
    if summary.empty:
        st.info("No students yet.")
    else:
        st.dataframe(summary, hide_index=True)
        st.bar_chart(summary.set_index("name")["attendance_%"])

        low = summary[(summary["total_days"] > 0) & (summary["attendance_%"] < config.LOW_ATTENDANCE_LIMIT)]
        if not low.empty:
            st.warning(
                f"Below {config.LOW_ATTENDANCE_LIMIT}% attendance: " + ", ".join(low["name"])
            )
