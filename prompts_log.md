# Prompts Used - Student Feedback Management System

## Prompt 1 - Requirements Generation

Act as a software engineer. Perform a Requirement Analysis for a "Student Feedback Management System" web application built using Python, Streamlit, and SQLite. Define:
1. Problem Statement and Objectives
2. Functional Requirements for these 5 features:
   - Feature 1: Submit Feedback (Student Name, Course Name, Rating from 1 to 5, Comments)
   - Feature 2: View Feedback Records
   - Feature 3: Average Rating
   - Feature 4: Highest Rated Course
   - Feature 5: Course-wise Rating Summary
3. Non-Functional Requirements (usability, validation, data persistence)
4. System Architecture and User Workflow

## Prompt 2 - Database Design

Design a SQLite database module (`database.py`) for the Student Feedback Management System.
Requirements:
- Create database `feedback.db` and table `feedback` with columns:
  `feedback_id` (INTEGER PRIMARY KEY AUTOINCREMENT),
  `student_name` (TEXT NOT NULL),
  `course_name` (TEXT NOT NULL),
  `rating` (INTEGER NOT NULL CHECK rating between 1 and 5),
  `comments` (TEXT).
- Write parameterized Python functions for:
  1. Initializing the database (`init_db`)
  2. Inserting a feedback record (`add_feedback`)
  3. Retrieving all feedback records (`get_all_feedback`)
  4. Computing the overall average rating and total count (`get_average_rating`)
  5. Finding the highest-rated course (`get_highest_rated_course`)
  6. Getting a course-wise rating summary (`get_course_wise_summary`)
- Include a `__main__` block to initialize the database and print table schema verification.

## Prompt 3 - Application Development

Build a Streamlit web application (`app.py`) for the Student Feedback Management System connected to `database.py` (`feedback.db`).
Use a sidebar navigation menu with 4 clear pages covering all 5 required features:
1. Submit Feedback: Form with Student Name, Course Name, Rating (1 to 5), and Comments, with validation and a success confirmation message.
2. View Feedback Records: Display all saved feedback records from SQLite in a clean table.
3. Summary & Highlights: Display Overall Average Rating, Total Feedback Count, and the Highest Rated Course.
4. Course-wise Rating Summary: Display a grouped summary table per course showing Total Feedback, Average Rating, Min Rating, and Max Rating.
Handle empty database states gracefully with helpful messages.

## Prompt 4 — Improvement & Bug-Fix Prompt

Apply these fixes and improvements to `app.py`:
1. Fix all 3 Pylance errors in `app.py` by removing the unsupported `alt=...` argument from every `st.dataframe(...)` call.
2. On the "View Feedback Records" page, add a Course filter dropdown ("All Courses" plus each unique course) and a Student Name search input to filter the table.
3. On the "Course-wise Rating Summary" page, add a clean `st.bar_chart` displaying the Average Rating per Course below the summary table.
4. Verify there are 0 Problems in `app.py` and confirm the Streamlit app runs cleanly without errors.

## Prompt 5 — Documentation

Complete Step 5 (Documentation) for the Student Feedback Management System and append this prompt to prompts_log.md under "## Prompt 5 — Documentation":

1. Create `requirements.txt` listing `streamlit` and `pandas`.
2. Create a clean, complete `README.md` covering:
   - Project Overview & Objective
   - Technology Stack (Python, Streamlit, SQLite, Virtual Environment)
   - Features Implemented (all 5 features)
   - Project Folder Structure
   - Database Schema (`feedback.db` -> `feedback` table)
   - Step-by-Step Setup & Run Instructions (venv setup, activation, pip install, `python database.py`, `streamlit run app.py`)
3. Query the actual rows and summary stats from `feedback.db`, read `prompts_log.md`, and create `PROJECT_REPORT.md` containing these exact 7 numbered sections:
   1. Problem Statement
   2. Features Implemented (all 5 features + our Prompt 4 improvements)
   3. Database Design (database name, table schema table, and SQL CREATE TABLE statement)
   4. Screenshots (embed all 5 images from `screenshots/` using Markdown image syntax with clear captions: `1_database_created.png`, `2_record_added.png`, `3_view_records.png`, `4_summary_calculation.png`, `5_course_wise_summary.png`)
   5. Prompts Used (include all prompts from `prompts_log.md`: Requirements, Database Design, Application Development, Improvement & Bug-Fix, and Documentation)
   6. Testing Performed (a test-case table covering empty-field validation, record insertion, viewing/filtering records, average rating, highest-rated course, and course-wise summary—using the real totals from `feedback.db`)
   7. Learning Outcomes

## Prompt 6 — UI/UX Polish

Upgrade the UI and UX of `app.py` to look like a modern, polished dashboard without breaking any existing SQLite functionality or introducing Pylance/runtime errors, and append this prompt to `prompts_log.md` under "## Prompt 6 — UI/UX Polish":

1. Add clean custom CSS via `st.markdown(..., unsafe_allow_html=True)` for:
   - A sleek header banner card with a subtle accent border and rounded corners.
   - Styled KPI metric cards with clean padding and subtle borders.
   - Tidy spacing and readable typography that looks great in both dark and light themes.
2. In the sidebar, show a small live "Quick Stats" box (Total Feedback count and Overall Average Rating) below the navigation menu.
3. On "Submit Feedback":
   - Place Student Name and Course Name side by side in two columns.
   - Use a star-formatted rating selector (`st.select_slider` from 1 to 5 with `format_func=lambda x: "⭐" * x + f" ({x}/5)"`).
   - Show a clean success banner and `st.toast("Feedback saved!")` on submit.
4. On "View Feedback Records":
   - Put the Course filter, Rating filter, and Student Name search side by side in 3 columns.
   - Format the Rating column visually (e.g., `5 ⭐`) and add a "Download CSV" button (`st.download_button`).
5. On "Summary & Highlights" and "Course-wise Rating Summary":
   - Replace the plain `st.bar_chart` with a clean horizontal Altair bar chart (`altair` is already installed) with clear horizontal course labels, value labels at the end of each bar, and a 0–5 rating scale so labels are never rotated or squished.
   - Add a small Rating Distribution chart (1 to 5 stars) on the Summary & Highlights page.
6. Ensure 0 Pylance problems, do not use unsupported arguments like `alt=` on `st.dataframe`, and verify all 4 pages render cleanly in the live app.

Improve the color palette and layout alignment of the app and note this in `prompts_log.md`:

1. Create `.streamlit/config.toml` with a cohesive modern light theme:
   - `primaryColor = "#4F46E5"` (Indigo accent for buttons, active radio, and sliders)
   - `backgroundColor = "#F8FAFC"` (Soft slate-white page background)
   - `secondaryBackgroundColor = "#FFFFFF"` (Crisp white sidebar & card surfaces)
   - `textColor = "#0F172A"` (Deep slate text for high contrast)
   - `font = "sans serif"`
2. Fix layout and alignment in `app.py` with custom CSS:
   - Constrain the main container to `max-width: 1100px`, centered, with tidy top padding (`1.5rem`).
   - Place the "Submit Feedback" form inside a clean centered card (`max-width: 760px`) with a subtle border (`#E2E8F0`) and soft shadow so fields don't stretch too wide.
   - Style all KPI metric cards with equal height, white background, subtle `#E2E8F0` border, indigo left accent bar, and balanced internal padding.
   - Style the Altair charts to match the `#4F46E5` indigo palette with a transparent background and clean `#334155` axis labels.
3. Align table columns cleanly using `st.column_config` (left-align text columns, center/right-align numeric & rating columns, and size columns neatly so nothing wraps awkwardly).
4. Restart the Streamlit server so `.streamlit/config.toml` takes effect, and verify 0 errors.
