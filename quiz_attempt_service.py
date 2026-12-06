from database import get_connection
import pandas as pd

def save_quiz_attempt(roll_no, quiz_title, score, total_questions):
    total_questions = int(total_questions)
    score = int(score)
    if total_questions < 1 or score < 0 or score > total_questions:
        raise ValueError("The quiz score is not valid.")
    if not str(quiz_title).strip():
        raise ValueError("Quiz title is required.")
    with get_connection() as conn:
        conn.execute("INSERT INTO quiz_attempts (roll_no, quiz_title, score, total_questions) VALUES (?, ?, ?, ?)",
                     (roll_no, quiz_title, int(score), int(total_questions)))

def get_quiz_attempts(roll_no=None):
    query="SELECT q.id,q.roll_no,s.name,q.quiz_title,q.score,q.total_questions,ROUND(q.score*100.0/NULLIF(q.total_questions,0),1) AS percentage,q.attempted_at FROM quiz_attempts q JOIN students s ON s.roll_no=q.roll_no"
    params=()
    if roll_no: query += " WHERE q.roll_no=?"; params=(roll_no,)
    query += " ORDER BY q.attempted_at DESC"
    with get_connection() as conn: return pd.read_sql_query(query,conn,params=params)
