import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "feedback.db"


def get_connection():
    """Return a SQLite connection to feedback.db."""
    return sqlite3.connect(DB_PATH)


def init_db():
    """Create the feedback table if it does not already exist."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS feedback (
                feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                course_name TEXT NOT NULL,
                rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
                comments TEXT
            )
            """
        )
        conn.commit()


def add_feedback(student_name: str, course_name: str, rating: int, comments: str):
    """Insert a new student feedback record."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO feedback (student_name, course_name, rating, comments)
            VALUES (?, ?, ?, ?)
            """,
            (student_name.strip(), course_name.strip(), int(rating), comments.strip()),
        )
        conn.commit()
        return cursor.lastrowid


def get_all_feedback():
    """Fetch all feedback records ordered by most recent first."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT feedback_id, student_name, course_name, rating, comments
            FROM feedback
            ORDER BY feedback_id DESC
            """
        )
        return cursor.fetchall()


def get_average_rating():
    """Return overall average rating and total feedback count."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT ROUND(AVG(rating), 2), COUNT(*) FROM feedback")
        avg_rating, total_count = cursor.fetchone()
        return avg_rating, total_count


def get_highest_rated_course():
    """Return the course(s) with the highest average rating."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT course_name, ROUND(AVG(rating), 2) AS avg_rating, COUNT(*) AS total_reviews
            FROM feedback
            GROUP BY course_name
            ORDER BY avg_rating DESC, total_reviews DESC
            """
        )
        rows = cursor.fetchall()
        if not rows:
            return []
        top_rating = rows[0][1]
        return [row for row in rows if row[1] == top_rating]


def get_course_wise_summary():
    """Return course-wise count, average, minimum, and maximum ratings."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT
                course_name,
                COUNT(*) AS total_feedback,
                ROUND(AVG(rating), 2) AS avg_rating,
                MIN(rating) AS min_rating,
                MAX(rating) AS max_rating
            FROM feedback
            GROUP BY course_name
            ORDER BY avg_rating DESC, total_feedback DESC
            """
        )
        return cursor.fetchall()


if __name__ == "__main__":
    init_db()
    print(f"Database created successfully at: {DB_PATH}")
    with get_connection() as conn:
        columns = conn.execute("PRAGMA table_info(feedback)").fetchall()
        print("\nTable 'feedback' schema:")
        for col in columns:
            print(f"  - {col[1]} ({col[2]})")
