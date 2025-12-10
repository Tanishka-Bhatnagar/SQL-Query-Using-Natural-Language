from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
import google.generativeai as genai

# ---------------- Gemini API setup ----------------
genai.configure(api_key="api_key")

# ---------------- Functions ----------------
def get_gemini_response(question, prompt):
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    response = model.generate_content([prompt[0], question])
    return response.text

def read_sql_query(sql, db):
    # use absolute path to avoid "no such table" errors
    db_path = os.path.join(os.path.dirname(__file__), db)
    print("Connecting to DB:", db_path)

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # debug: show all tables
    cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
    print("Tables in DB:", cur.fetchall())

    cursor = cur.execute(sql)
    rows = cursor.fetchall()
    conn.commit()
    conn.close()

    for row in rows:
        print(row)
    return rows

def list_all_tables(db):
    db_path = os.path.join(os.path.dirname(__file__), db)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [row[0] for row in cur.fetchall()]
    conn.close()
    return tables

# ---------------- Prompt for Gemini ----------------
prompt = [
    """
    You are an expert in converting English questions to SQL queries!
    The database has the following tables:

    STUDENT(Name, Class, Section, Marks)
    TEACHER(Name, Subject, Class)
    COURSE(Course_Name, Duration, Teacher)
    ATTENDANCE(Student_Name, Date, Status)

    Examples:
    - How many students are in Data Science class? → SELECT COUNT(*) FROM STUDENT WHERE Class='Data Science';
    - Who teaches DevOps class? → SELECT Name FROM TEACHER WHERE Class='Devops';
    - List students with marks > 90 along with their teacher → SELECT STUDENT.Name, TEACHER.Name FROM STUDENT JOIN TEACHER ON STUDENT.Class = TEACHER.Class WHERE Marks>90;
    - Show attendance for Tanisha on 2025-12-01 → SELECT * FROM ATTENDANCE WHERE Student_Name='Tanisha' AND Date='2025-12-01';

    IMPORTANT:
    - To list all tables, always use:
      SELECT name FROM sqlite_master WHERE type='table';
    - Never use SHOW TABLES because it is not supported in SQLite.
    - The SQL code should not have triple quotes or the word "sql" at the beginning or end.
    """
]


# ---------------- Streamlit App ----------------
st.set_page_config(page_title="AI SQL Retriever")
st.header("Gemini App To Retrieve SQL Data (Multiple Tables)")

question = st.text_input("Ask a question:", key="input")
submit = st.button("Ask")

st.subheader("Database Tools")

if st.button("Show All Tables"):
    tables = list_all_tables("student.db")
    st.write("### Available Tables:")
    for t in tables:
        st.write(f"- **{t}**")

if submit and question.strip() != "":
    response = get_gemini_response(question, prompt)
    st.subheader("Generated SQL Query:")
    st.code(response)

    try:
        data = read_sql_query(response, "student.db")
        st.subheader("Query Results:")
        for row in data:
            st.write(row)
    except Exception as e:
        st.error(f"Error executing query: {e}")
