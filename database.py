import sqlite3
import os

DATABASE_NAME = "grade_api.db"

def initialize_database():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        marks TEXT NOT NULL,
        average REAL NOT NULL,
        grade TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

def save_student(name, age, marks, average, grade):
    print("save_student() called")
    print("Database path:", os.path.abspath(DATABASE_NAME))

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (name, age, marks, average, grade)
        VALUES (?, ?, ?, ?, ?)
    """, (
        name,
        age,
        str(marks),
        average,
        grade
    ))

    print("Row inserted")

    conn.commit()
    conn.close()
    
def get_all_students():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM students
    """)
    students = cursor.fetchall()
    
    conn.close()
    
    return students

def student_by_id(id):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM students
        wHERE id = ?
        """,
        (id,)
    )
    student = cursor.fetchone()
    
    conn.close()
    
    return student

def update_student(name, age, marks, average, grade, id):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute("""
        UPDATE students
        SET
            name = ?,
            age = ?,
            marks = ?,
            average = ?,
            grade = ?
        WHERE id = ?;
        """,
        (name,
        age,
        str(marks),
        average,
        grade,
        id
    ))  
    rows_updated = cursor.rowcount

    conn.commit()
    conn.close()

    return rows_updated

def delete_student(id):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute("""
        DELETE FROM students
        WHERE id = ?
    """, (id,)
    )
    
    rows_deleted = cursor.rowcount
    
    conn.commit()
    conn.close()

    return rows_deleted
