import sqlite3
import os

# ensure database is created in the same folder as this script
db_path = os.path.join(os.path.dirname(__file__), "student.db")
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# ------------------ creating STUDENT table ------------------
cursor.execute('''
CREATE TABLE IF NOT EXISTS STUDENT(
    Name VARCHAR(20),
    Class VARCHAR(20),
    Section VARCHAR(20),
    Marks INT
)
''')

cursor.execute("INSERT INTO STUDENT VALUES('Tanisha','Data Science','A',90)")
cursor.execute("INSERT INTO STUDENT VALUES('Madhuri','Data Science','B',95)")
cursor.execute("INSERT INTO STUDENT VALUES('Vikas','Devops','B',85)")
cursor.execute("INSERT INTO STUDENT VALUES('Tarun','Devops','A',94)")

# ------------------ creating TEACHER table ------------------
cursor.execute('''
CREATE TABLE IF NOT EXISTS TEACHER(
    Name VARCHAR(20),
    Subject VARCHAR(20),
    Class VARCHAR(20)
)
''')

cursor.execute("INSERT INTO TEACHER VALUES('Madhuri','Data Science','A')")
cursor.execute("INSERT INTO TEACHER VALUES('Tarun','Devops','B')")

# ------------------ creating COURSE table ------------------
cursor.execute('''
CREATE TABLE IF NOT EXISTS COURSE(
    Course_Name VARCHAR(30),
    Duration VARCHAR(20),
    Teacher VARCHAR(20)
)
''')

cursor.execute("INSERT INTO COURSE VALUES('Data Science Basics','3 Months','Madhuri')")
cursor.execute("INSERT INTO COURSE VALUES('DevOps Mastery','4 Months','Tarun')")

# ------------------ creating ATTENDANCE table ------------------
cursor.execute('''
CREATE TABLE IF NOT EXISTS ATTENDANCE(
    Student_Name VARCHAR(20),
    Date TEXT,
    Status VARCHAR(10)
)
''')

cursor.execute("INSERT INTO ATTENDANCE VALUES('Tanisha','2025-12-01','Present')")
cursor.execute("INSERT INTO ATTENDANCE VALUES('Vikas','2025-12-01','Absent')")

# display inserted records
tables = ['STUDENT', 'TEACHER', 'COURSE', 'ATTENDANCE']
for table in tables:
    print(f"\nRecords in {table}:")
    rows = cursor.execute(f"SELECT * FROM {table}").fetchall()
    for row in rows:
        print(row)

# commit and close
connection.commit()
connection.close()
