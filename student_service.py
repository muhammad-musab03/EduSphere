"""
student_service.py — student records and marks
-----------------------------------------------
Plain Python functions that read and write the database.
The Streamlit pages call these functions. (In Phase 3 the AI agent
will call the SAME functions, so we write them once and reuse them.)
"""

import pandas as pd

from database import get_connection


# ---------- Students --------------------------------------------------------
def add_student(roll_no, name, class_name, email=""):
    roll_no = str(roll_no or "").strip()
    name = str(name or "").strip()
    class_name = str(class_name or "").strip()
    email = str(email or "").strip()
    if not roll_no or not name or not class_name:
        raise ValueError("Roll number, name and class are required.")
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO students (roll_no, name, class_name, email) VALUES (?, ?, ?, ?)",
            (roll_no, name, class_name, email),
        )


def delete_student(roll_no):
    with get_connection() as conn:
        conn.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))


def get_all_students():
    """Return all students as a table (pandas DataFrame)."""
    with get_connection() as conn:
        return pd.read_sql_query("SELECT * FROM students ORDER BY roll_no", conn)


def find_student(roll_no):
    """Return one student as a dictionary, or None if not found."""
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,)).fetchone()
    return dict(row) if row else None


def import_students_from_csv(csv_file):
    """CSV columns: roll_no, name, class_name, email. Returns how many were added."""
    df = pd.read_csv(csv_file, dtype=str).fillna("")

    needed = {"roll_no", "name", "class_name"}
    if not needed.issubset(df.columns):
        raise ValueError(f"The CSV must have these columns: {', '.join(sorted(needed))}")

    rows = []
    for _, row in df.iterrows():
        roll_no = str(row["roll_no"]).strip()
        name = str(row["name"]).strip()
        class_name = str(row["class_name"]).strip()
        email = str(row.get("email", "")).strip()
        if not roll_no or not name or not class_name:
            continue
        rows.append((roll_no, name, class_name, email))

    if not rows:
        raise ValueError("No complete student rows were found in this file.")

    with get_connection() as conn:
        before = conn.total_changes
        conn.executemany(
            "INSERT OR IGNORE INTO students (roll_no, name, class_name, email) VALUES (?, ?, ?, ?)",
            rows,
        )
        return conn.total_changes - before


# ---------- Results (marks) -------------------------------------------------
def add_result(roll_no, subject, marks, total_marks=100):
    subject = str(subject or "").strip()
    marks = float(marks)
    total_marks = float(total_marks)
    if not subject:
        raise ValueError("Subject is required.")
    if total_marks <= 0 or marks < 0 or marks > total_marks:
        raise ValueError("Marks must be between zero and the total marks, and total marks must be positive.")
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO results (roll_no, subject, marks, total_marks) VALUES (?, ?, ?, ?)",
            (roll_no, subject.strip(), marks, total_marks),
        )


def get_results(roll_no=None):
    """All results, or only one student's results. Includes a percentage column."""
    query = """
        SELECT r.roll_no, s.name, r.subject, r.marks, r.total_marks,
               ROUND(r.marks * 100.0 / r.total_marks, 1) AS percentage
        FROM results r
        JOIN students s ON s.roll_no = r.roll_no
    """
    params = ()
    if roll_no:
        query += " WHERE r.roll_no = ?"
        params = (roll_no,)
    query += " ORDER BY r.roll_no, r.subject"

    with get_connection() as conn:
        return pd.read_sql_query(query, conn, params=params)
