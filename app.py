import altair as alt
import pandas as pd
import streamlit as st
from database import (
    add_feedback,
    get_all_feedback,
    get_average_rating,
    get_course_wise_summary,
    get_highest_rated_course,
    init_db,
)

ACCENT_COLOR = "#4F46E5"
TEXT_COLOR = "#334155"
GRID_COLOR = "#E2E8F0"
COURSE_SUMMARY_COLUMNS = [
    "Course Name",
    "Total Feedback",
    "Average Rating",
    "Min Rating",
    "Max Rating",
]

st.set_page_config(
    page_title="Student Feedback Management System",
    page_icon="🎓",
    layout="wide",
)

init_db()
average_rating, total_count = get_average_rating()

st.markdown(
    """
    <style>
    section.main > div.block-container {
        max-width: 1100px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    .app-hero {
        margin-bottom: 1.5rem;
        padding: 1.5rem 1.75rem;
        border: 1px solid #C7D2FE;
        border-top: 4px solid #4F46E5;
        border-radius: 18px;
        background: linear-gradient(120deg, #FFFFFF 0%, #EEF2FF 100%);
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.06);
    }

    .app-hero .eyebrow {
        margin: 0 0 0.35rem;
        color: #4F46E5;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .app-hero h1 {
        margin: 0;
        color: #0F172A;
        font-size: clamp(1.7rem, 3vw, 2.25rem);
        line-height: 1.2;
    }

    .app-hero p:last-child {
        margin: 0.55rem 0 0;
        color: #475569;
        font-size: 1rem;
    }

    .st-key-feedback_form {
        max-width: 760px;
        margin: 0 auto;
        padding: 1.25rem 1.5rem;
        border: 1px solid #E2E8F0;
        border-radius: 18px;
        background: #FFFFFF;
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.07);
    }

    .st-key-kpi-total,
    .st-key-kpi-average,
    .st-key-kpi-highest {
        height: 100%;
        min-height: 132px;
        padding: 1rem 1.1rem;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #4F46E5;
        border-radius: 15px;
        background: #FFFFFF;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.045);
    }

    .st-key-kpi-total [data-testid="stMetricLabel"] p,
    .st-key-kpi-average [data-testid="stMetricLabel"] p,
    .st-key-kpi-highest [data-testid="stMetricLabel"] p {
        color: #475569;
        font-weight: 600;
    }

    .st-key-kpi-highest [data-testid="stMetricValue"] div {
        font-size: 1.15rem;
        line-height: 1.25;
        white-space: normal;
    }

    .st-key-quick-stats {
        padding: 0.75rem 0.85rem;
        border: 1px solid #E2E8F0;
        border-radius: 13px;
        background: #FFFFFF;
        box-shadow: 0 6px 16px rgba(15, 23, 42, 0.04);
    }

    .st-key-quick-stats [data-testid="stMetricValue"] div {
        font-size: 1.25rem;
    }

    .st-key-quick-stats [data-testid="stMetricLabel"] p {
        color: #475569;
        font-size: 0.8rem;
    }

    @media (max-width: 640px) {
        .app-hero {
            padding: 1.2rem;
        }

        .st-key-feedback_form {
            padding: 1rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="app-hero">
        <p class="eyebrow">Student feedback dashboard</p>
        <h1>Student Feedback Management System</h1>
        <p>Collect feedback, explore course ratings, and turn student voices into insight.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

menu = st.sidebar.radio(
    "Navigation",
    [
        "Submit Feedback",
        "View Feedback Records",
        "Summary & Highlights",
        "Course-wise Rating Summary",
    ],
)

with st.sidebar.container(key="quick-stats", border=True):
    st.markdown("**Quick Stats**")
    st.metric("Total feedback", total_count)
    average_display = (
        f"{average_rating:.2f} / 5.00"
        if average_rating is not None
        else "No ratings yet"
    )
    st.metric("Overall average", average_display)


def build_course_rating_chart(summary_df: pd.DataFrame):
    course_sort = alt.SortField(field="Average Rating", order="descending")
    rating_scale = alt.Scale(domain=[0, 5], nice=False)
    bars = (
        alt.Chart(summary_df)
        .mark_bar(color=ACCENT_COLOR, cornerRadiusEnd=6)
        .encode(
            x=alt.X(
                "Average Rating:Q",
                title="Average rating (out of 5)",
                scale=rating_scale,
                axis=alt.Axis(values=[0, 1, 2, 3, 4, 5], grid=True),
            ),
            y=alt.Y(
                "Course Name:N",
                title=None,
                sort=course_sort,
                axis=alt.Axis(labelLimit=280),
            ),
            tooltip=[
                alt.Tooltip("Course Name:N", title="Course"),
                alt.Tooltip("Average Rating:Q", title="Average rating", format=".2f"),
                alt.Tooltip("Total Feedback:Q", title="Feedback count", format="d"),
            ],
        )
    )
    labels = (
        alt.Chart(summary_df)
        .mark_text(align="right", dx=-8, color="#FFFFFF", fontWeight="bold")
        .encode(
            x=alt.X("Average Rating:Q", scale=rating_scale, axis=None),
            y=alt.Y("Course Name:N", sort=course_sort, axis=None),
            text=alt.Text("Average Rating:Q", format=".2f"),
        )
    )
    return (
        (bars + labels)
        .properties(height=max(170, 42 * len(summary_df)))
        .properties(
            description="Horizontal bars compare course average ratings on a zero-to-five scale."
        )
        .configure(background="transparent")
        .configure_view(stroke=None)
        .configure_axis(
            labelColor=TEXT_COLOR,
            titleColor=TEXT_COLOR,
            gridColor=GRID_COLOR,
            domainColor=GRID_COLOR,
            tickColor=GRID_COLOR,
            labelFontSize=12,
            titleFontSize=12,
        )
    )


def build_rating_distribution_chart(ratings: list[int]):
    rating_values = list(range(1, 6))
    rating_counts = [ratings.count(rating) for rating in rating_values]
    distribution_df = pd.DataFrame(
        {
            "Rating": rating_values,
            "Rating Label": [
                f"{rating} " + "⭐" * rating for rating in rating_values
            ],
            "Feedback Count": rating_counts,
        }
    )
    count_max = max(rating_counts, default=0) + 1
    rating_sort = alt.SortField(field="Rating", order="ascending")
    count_scale = alt.Scale(domain=[0, max(1, count_max)], nice=False)
    bars = (
        alt.Chart(distribution_df)
        .mark_bar(color=ACCENT_COLOR, cornerRadiusEnd=6)
        .encode(
            x=alt.X(
                "Feedback Count:Q",
                title="Submissions",
                scale=count_scale,
                axis=alt.Axis(tickMinStep=1, grid=True),
            ),
            y=alt.Y(
                "Rating Label:N",
                title=None,
                sort=rating_sort,
                axis=alt.Axis(labelLimit=150),
            ),
            tooltip=[
                alt.Tooltip("Rating:Q", title="Rating", format="d"),
                alt.Tooltip("Feedback Count:Q", title="Submissions", format="d"),
            ],
        )
    )
    labels = (
        alt.Chart(distribution_df)
        .mark_text(align="left", dx=8, color=TEXT_COLOR, fontWeight="bold")
        .encode(
            x=alt.X("Feedback Count:Q", scale=count_scale, axis=None),
            y=alt.Y("Rating Label:N", sort=rating_sort, axis=None),
            text=alt.Text("Feedback Count:Q", format="d"),
        )
    )
    return (
        (bars + labels)
        .properties(height=210)
        .properties(
            description="The chart compares feedback counts for one-to-five-star ratings."
        )
        .configure(background="transparent")
        .configure_view(stroke=None)
        .configure_axis(
            labelColor=TEXT_COLOR,
            titleColor=TEXT_COLOR,
            gridColor=GRID_COLOR,
            domainColor=GRID_COLOR,
            tickColor=GRID_COLOR,
            labelFontSize=12,
            titleFontSize=12,
        )
    )


if menu == "Submit Feedback":
    st.header("Submit feedback")
    st.caption("Share a course experience in a few quick steps.")

    with st.form("feedback_form", clear_on_submit=True):
        student_col, course_col = st.columns(2)
        with student_col:
            student_name = st.text_input(
                "Student name",
                placeholder="e.g., Ananya Sharma",
            )
        with course_col:
            course_name = st.text_input(
                "Course name",
                placeholder="e.g., Python Programming",
            )
        rating = st.select_slider(
            "Your rating",
            options=[1, 2, 3, 4, 5],
            value=5,
            format_func=lambda x: "⭐" * x + f" ({x}/5)",
        )
        comments = st.text_area(
            "Comments",
            placeholder="What worked well, and what could be improved?",
        )
        submitted = st.form_submit_button("Submit feedback", type="primary")

        if submitted:
            if not student_name.strip():
                st.error("Please enter the Student Name.")
            elif not course_name.strip():
                st.error("Please enter the Course Name.")
            else:
                feedback_id = add_feedback(
                    student_name,
                    course_name,
                    rating,
                    comments,
                )
                st.success(
                    f"Feedback saved successfully (ID: {feedback_id}). "
                    f"Thank you, {student_name.strip()}!"
                )
                st.toast("Feedback saved!")

elif menu == "View Feedback Records":
    st.header("Feedback records")
    st.caption("Search and filter the saved submissions, then export the current view.")
    records = get_all_feedback()

    if not records:
        st.info("No feedback records found yet. Submit feedback to add the first entry.")
    else:
        df = pd.DataFrame(
            records,
            columns=["Feedback ID", "Student Name", "Course Name", "Rating", "Comments"],
        )
        filter_course_col, filter_rating_col, search_col = st.columns(
            3,
            vertical_alignment="bottom",
        )
        with filter_course_col:
            course_options = ["All Courses", *sorted(df["Course Name"].unique())]
            selected_course = st.selectbox("Course", course_options)
        with filter_rating_col:
            selected_rating = st.selectbox(
                "Rating",
                [0, 1, 2, 3, 4, 5],
                format_func=lambda value: (
                    "All ratings" if value == 0 else f"{value} ⭐"
                ),
            )
        with search_col:
            student_search = st.text_input("Student name", placeholder="Search names")

        filtered_df = df
        if selected_course != "All Courses":
            filtered_df = filtered_df[
                filtered_df["Course Name"] == selected_course
            ]
        if selected_rating:
            filtered_df = filtered_df[filtered_df["Rating"] == selected_rating]
        if student_search.strip():
            filtered_df = filtered_df[
                filtered_df["Student Name"].str.contains(
                    student_search.strip(),
                    case=False,
                    na=False,
                    regex=False,
                )
            ]

        result_col, download_col = st.columns(
            [4, 1],
            vertical_alignment="center",
        )
        with result_col:
            st.caption(f"{len(filtered_df)} matching feedback records")
        with download_col:
            st.download_button(
                "Download CSV",
                data=filtered_df.to_csv(index=False).encode("utf-8"),
                file_name="student_feedback.csv",
                mime="text/csv",
                icon=":material/download:",
                width="stretch",
            )

        if filtered_df.empty:
            st.info("No feedback records match the selected filters.")
        else:
            display_df = filtered_df.copy()
            display_df["Rating"] = (
                filtered_df["Rating"]
                .astype("int64")
                .map(lambda value: f"{value} ⭐")
            )
            st.dataframe(
                display_df,
                hide_index=True,
                column_config={
                    "Feedback ID": st.column_config.NumberColumn(
                        label="Feedback ID",
                        width="small",
                        format="%d",
                        alignment="right",
                    ),
                    "Student Name": st.column_config.TextColumn(
                        label="Student name",
                        width="medium",
                        alignment="left",
                    ),
                    "Course Name": st.column_config.TextColumn(
                        label="Course name",
                        width="large",
                        alignment="left",
                    ),
                    "Rating": st.column_config.TextColumn(
                        label="Rating",
                        width="small",
                        alignment="center",
                    ),
                    "Comments": st.column_config.TextColumn(
                        label="Comments",
                        width="large",
                        alignment="left",
                    ),
                },
            )

elif menu == "Summary & Highlights":
    st.header("Summary & highlights")
    if total_count == 0:
        st.info("No feedback data is available yet. Submit feedback to see summary insights.")
    else:
        top_courses = get_highest_rated_course()
        course_summary = get_course_wise_summary()
        summary_df = pd.DataFrame(course_summary, columns=COURSE_SUMMARY_COLUMNS)
        top_names = ", ".join(row[0] for row in top_courses)
        top_score = top_courses[0][1]
        average_display = f"{average_rating:.2f} / 5.00"

        total_col, average_col, highest_col = st.columns(3, gap="medium")
        with total_col:
            with st.container(key="kpi-total", border=True, height="stretch"):
                st.metric("Total feedback", total_count)
        with average_col:
            with st.container(key="kpi-average", border=True, height="stretch"):
                st.metric("Overall average rating", average_display)
        with highest_col:
            with st.container(key="kpi-highest", border=True, height="stretch"):
                st.metric(
                    "Highest rated course",
                    top_names,
                    f"{top_score:.2f} / 5.00",
                )

        st.subheader("Rating insights")
        course_chart_col, distribution_chart_col = st.columns(2, gap="large")
        with course_chart_col:
            with st.container(border=True):
                st.markdown("**Average rating by course**")
                st.altair_chart(
                    build_course_rating_chart(summary_df),
                )
        with distribution_chart_col:
            with st.container(border=True):
                st.markdown("**Rating distribution**")
                all_records = get_all_feedback()
                st.altair_chart(
                    build_rating_distribution_chart(
                        [record[3] for record in all_records]
                    ),
                )

        st.subheader("Highest rated course details")
        top_df = pd.DataFrame(
            top_courses,
            columns=["Course Name", "Average Rating", "Total Reviews"],
        )
        st.dataframe(
            top_df,
            hide_index=True,
            column_config={
                "Course Name": st.column_config.TextColumn(
                    label="Course name",
                    width="large",
                    alignment="left",
                ),
                "Average Rating": st.column_config.NumberColumn(
                    label="Average rating",
                    width="medium",
                    format="%.2f",
                    alignment="right",
                ),
                "Total Reviews": st.column_config.NumberColumn(
                    label="Total reviews",
                    width="small",
                    format="%d",
                    alignment="right",
                ),
            },
        )

elif menu == "Course-wise Rating Summary":
    st.header("Course-wise rating summary")
    summary = get_course_wise_summary()

    if not summary:
        st.info("No feedback data is available yet. Submit feedback to see course summaries.")
    else:
        summary_df = pd.DataFrame(summary, columns=COURSE_SUMMARY_COLUMNS)
        st.caption("Compare submission volume and rating ranges for every course.")
        st.dataframe(
            summary_df,
            hide_index=True,
            column_config={
                "Course Name": st.column_config.TextColumn(
                    label="Course name",
                    width="large",
                    alignment="left",
                ),
                "Total Feedback": st.column_config.NumberColumn(
                    label="Total feedback",
                    width="medium",
                    format="%d",
                    alignment="right",
                ),
                "Average Rating": st.column_config.NumberColumn(
                    label="Average rating",
                    width="medium",
                    format="%.2f",
                    alignment="right",
                ),
                "Min Rating": st.column_config.NumberColumn(
                    label="Minimum rating",
                    width="small",
                    format="%d",
                    alignment="right",
                ),
                "Max Rating": st.column_config.NumberColumn(
                    label="Maximum rating",
                    width="small",
                    format="%d",
                    alignment="right",
                ),
            },
        )

        with st.container(border=True):
            st.markdown("**Average rating by course**")
            st.altair_chart(
                build_course_rating_chart(summary_df),
            )
