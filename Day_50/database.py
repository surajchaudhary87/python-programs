
import sqlite3
from contextlib import closing
from pathlib import Path

DB_NAME = Path(__file__).resolve().with_name(
    "student_management.db"
)


def initialize_database():
    with closing(sqlite3.connect(DB_NAME)) as connection:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    course TEXT NOT NULL,
                    marks REAL NOT NULL CHECK(marks BETWEEN 0 AND 100)
                )
            """)


def add_student(student):
    with closing(sqlite3.connect(DB_NAME)) as connection:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO students (name, course, marks)
                VALUES (?, ?, ?)
                """,
                (student.name, student.course, student.marks)
            )
            return cursor.lastrowid


def get_all_students():
    with closing(sqlite3.connect(DB_NAME)) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute(
            "SELECT * FROM students ORDER BY id"
        ).fetchall()

        return [dict(row) for row in rows]


def search_student(student_id):
    with closing(sqlite3.connect(DB_NAME)) as connection:
        connection.row_factory = sqlite3.Row

        row = connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        return dict(row) if row else None


def update_student(student_id, student):
    with closing(sqlite3.connect(DB_NAME)) as connection:
        with connection:
            cursor = connection.execute(
                """
                UPDATE students
                SET name = ?, course = ?, marks = ?
                WHERE id = ?
                """,
                (
                    student.name,
                    student.course,
                    student.marks,
                    student_id
                )
            )

            return cursor.rowcount > 0


def delete_student(student_id):
    with closing(sqlite3.connect(DB_NAME)) as connection:
        with connection:
            cursor = connection.execute(
                "DELETE FROM students WHERE id = ?",
                (student_id,)
            )

            return cursor.rowcount > 0


def calculate_average():
    with closing(sqlite3.connect(DB_NAME)) as connection:
        result = connection.execute(
            "SELECT AVG(marks) FROM students"
        ).fetchone()

        return result[0] or 0
