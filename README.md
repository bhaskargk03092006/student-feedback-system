# Student Feedback Management System

## Project Overview & Objective

The Student Feedback Management System is a small web application for collecting student feedback about courses and reviewing course ratings. It uses Streamlit for the interface and SQLite for persistent storage. Its objective is to make feedback submission simple and provide useful overall and course-level summaries.

## Technology Stack

- **Python** — application and database logic
- **Streamlit** — interactive web interface
- **Altair** — horizontal rating and distribution charts
- **SQLite** — local, file-based database stored in `feedback.db`
- **Virtual environment** — isolates the project's Python packages
- **Pandas** — formats records and summaries for display

## Features Implemented

1. **Submit Feedback** — collect student name and course side by side, select a star-formatted rating from 1 to 5, and add optional comments. Required names are validated; successful submissions show a confirmation and toast.
2. **View Feedback Records** — show saved records in a table, with course and rating filters, case-insensitive student-name search, star-formatted ratings, and filtered CSV export.
3. **Overall Average Rating** — show the average rating across all feedback and the total submission count, alongside course-rating and rating-distribution charts.
4. **Highest Rated Course** — identify the course or courses with the highest average rating.
5. **Course-wise Rating Summary** — show each course's feedback count, average, minimum, and maximum rating, with a labeled horizontal average-rating chart.

The sidebar includes live total and average quick stats. The interface uses a light indigo theme, styled KPI cards, and a centered feedback form. Empty database states display helpful messages.

## Project Folder Structure

```text
student-feedback-system/
├── app.py
├── database.py
├── feedback.db
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
├── prompts_log.md
├── .streamlit/
│   └── config.toml
├── screenshots/
│   ├── 1_database_created.png
│   ├── 2_record_added.png
│   ├── 3_view_records.png
│   ├── 4_summary_calculation.png
│   └── 5_course_wise_summary.png
└── venv/                 # Local virtual environment created during setup
```

`feedback.db` is created automatically by `database.py` if it does not exist. The `venv/` folder is generated locally and does not need to be copied between machines.

## Database Schema

The SQLite database file is `feedback.db`, located beside the Python files. It contains a `feedback` table with these columns:

| Column | Type | Constraints |
| --- | --- | --- |
| `feedback_id` | INTEGER | Primary key, auto-increment |
| `student_name` | TEXT | Not null |
| `course_name` | TEXT | Not null |
| `rating` | INTEGER | Not null; must be between 1 and 5 |
| `comments` | TEXT | Optional |

## Setup & Run Instructions

Run these commands in PowerShell from the directory containing the project folder:

```powershell
cd student-feedback-system
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python database.py
streamlit run app.py
```

The database command initializes `feedback.db` and prints the table columns. Streamlit then starts the application and prints its local URL (normally `http://localhost:8501`) in the terminal.

To leave the virtual environment when finished, run:

```powershell
deactivate
```
