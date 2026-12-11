# Student Feedback Management System — Project Report

## 1. Problem Statement

Students need a straightforward way to share feedback about courses, while educators need a way to review responses and compare course ratings. This project provides a local web application for submitting and viewing feedback, calculating rating summaries, and identifying highly rated courses. SQLite preserves records between application runs.

## 2. Features Implemented

The application implements the five required features:

1. **Submit Feedback:** accepts student name, course name, a star-formatted rating from 1 to 5, and optional comments. It validates that the student and course names are not blank, then confirms successful submissions with a banner and toast.
2. **View Feedback Records:** displays saved records in a table with course and rating filters, case-insensitive student-name search, star-formatted ratings, and filtered CSV download.
3. **Average Rating:** reports the overall average rating and total number of feedback submissions. The summary page also shows course averages and a one-to-five-star rating distribution.
4. **Highest Rated Course:** displays the course with the highest average rating and its rating details.
5. **Course-wise Rating Summary:** displays feedback count, average rating, minimum rating, and maximum rating for each course, alongside a labeled horizontal rating chart.

Prompt 4 added the course and student filters and corrected unsupported dataframe arguments. Prompt 6 polished the light indigo theme, dashboard header, KPI cards, responsive form layout, live sidebar quick stats, and aligned table columns. Empty database states show helpful messages.

## 3. Database Design

**Database:** `feedback.db`  
**Table:** `feedback`

| Column | Type | Constraints / Purpose |
| --- | --- | --- |
| `feedback_id` | INTEGER | Primary key; auto-incrementing record identifier |
| `student_name` | TEXT | Required student name |
| `course_name` | TEXT | Required course name |
| `rating` | INTEGER | Required rating constrained to 1–5 |
| `comments` | TEXT | Optional feedback comments |

The table is initialized with this SQL statement:

```sql
CREATE TABLE IF NOT EXISTS feedback (
    feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT NOT NULL,
    course_name TEXT NOT NULL,
    rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
    comments TEXT
);
```

## 4. Screenshots

### Screenshot 1 — Database created

![Screenshot 1: Database created successfully](screenshots/1_database_created.png)

### Screenshot 2 — Feedback record added

![Screenshot 2: Feedback record added successfully](screenshots/2_record_added.png)

### Screenshot 3 — Feedback records

![Screenshot 3: Feedback records table](screenshots/3_view_records.png)

### Screenshot 4 — Summary calculation

![Screenshot 4: Overall rating summary and highest rated course](screenshots/4_summary_calculation.png)

### Screenshot 5 — Course-wise summary and chart

![Screenshot 5: Course-wise rating summary and bar chart](screenshots/5_course_wise_summary.png)

## 5. Prompts Used

### Prompt 1 — Requirements Generation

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

### Prompt 2 — Database Design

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

### Prompt 3 — Application Development

Build a Streamlit web application (`app.py`) for the Student Feedback Management System connected to `database.py` (`feedback.db`).
Use a sidebar navigation menu with 4 clear pages covering all 5 required features:
1. Submit Feedback: Form with Student Name, Course Name, Rating (1 to 5), and Comments, with validation and a success confirmation message.
2. View Feedback Records: Display all saved feedback records from SQLite in a clean table.
3. Summary & Highlights: Display Overall Average Rating, Total Feedback Count, and the Highest Rated Course.
4. Course-wise Rating Summary: Display a grouped summary table per course showing Total Feedback, Average Rating, Min Rating, and Max Rating.
Handle empty database states gracefully with helpful messages.

### Prompt 4 — Improvement & Bug-Fix Prompt

Apply these fixes and improvements to `app.py`:
1. Fix all 3 Pylance errors in `app.py` by removing the unsupported `alt=...` argument from every `st.dataframe(...)` call.
2. On the "View Feedback Records" page, add a Course filter dropdown ("All Courses" plus each unique course) and a Student Name search input to filter the table.
3. On the "Course-wise Rating Summary" page, add a clean `st.bar_chart` displaying the Average Rating per Course below the summary table.
4. Verify there are 0 Problems in `app.py` and confirm the Streamlit app runs cleanly without errors.

### Prompt 5 — Documentation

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

### Prompt 6 — UI/UX Polish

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

## 6. Testing Performed

Database values below were queried directly from `feedback.db`. There are **12 records**, a rating sum of **53**, and an overall average of **4.42 / 5.00**. `Database Management Systems` is highest-rated at **5.00 / 5.00** across four feedback entries.

| Test case | Expected / observed result | Status |
| --- | --- | --- |
| Empty-field validation | Submitting with the student name blank displays “Please enter the Student Name.” | Pass |
| Record insertion | The six requested sample submissions were added (IDs 6–11), followed by the screenshot record (ID 12); the database now contains 12 records. | Pass |
| Viewing and filtering records | The refreshed records page displays all 12 saved entries; course filtering and case-insensitive student-name search are available. | Pass |
| Overall average rating | 53 total rating points across 12 records; displayed average is 4.42 / 5.00. | Pass |
| Highest-rated course | Database Management Systems: 5.00 average rating across 4 records. | Pass |
| Course-wise summary | The grouped table and bar chart show the per-course counts and ratings listed below. | Pass |

### Queried feedback records

| ID | Student | Course | Rating | Comments |
| ---: | --- | --- | ---: | --- |
| 1 | Bhaskar | python | 4 | good |
| 2 | Rahul Verma | python | 5 | Good pace, would love a few more practice problems. |
| 3 | Priya Nair | Database Management Systems | 5 | SQL queries and normalization were taught very well. |
| 4 | Karthik Rao | Database Management Systems | 5 | Best course this semester, very practical examples. |
| 5 | Sneha Patel | Web Development | 3 | Helpful content, but the CSS section felt rushed. |
| 6 | Ananya Sharma | Python Programming | 5 | Clear explanations and great hands-on labs. |
| 7 | Rahul Verma | Python Programming | 4 | Good pace, would love a few more practice problems. |
| 8 | Priya Nair | Database Management Systems | 5 | SQL queries and normalization were taught very well. |
| 9 | Karthik Rao | Database Management Systems | 5 | Best course this semester, very practical examples. |
| 10 | Sneha Patel | Web Development | 3 | Helpful content, but the CSS section felt rushed. |
| 11 | Arjun Mehta | Web Development | 4 | Enjoyed building the mini project at the end. |
| 12 | Meera Iyer | Python Programming | 5 | Clear lessons and practical exercises. |

### Queried course-wise summary

| Course | Feedback | Average | Minimum | Maximum |
| --- | ---: | ---: | ---: | ---: |
| Database Management Systems | 4 | 5.00 | 5 | 5 |
| Python Programming | 3 | 4.67 | 4 | 5 |
| Web Development | 3 | 3.33 | 3 | 4 |
| python | 2 | 4.50 | 4 | 5 |

Course names are grouped as entered, so the existing lowercase `python` records are separate from `Python Programming`.

## 7. Learning Outcomes

- Practiced separating application presentation from reusable SQLite database operations.
- Used parameterized SQL statements and database constraints to store valid feedback.
- Built Streamlit forms, navigation, validation, data tables, filters, metrics, and charts.
- Used Pandas to prepare database results for display and analysis.
- Learned to verify application behavior against real persisted data and document both test results and existing data conditions.
