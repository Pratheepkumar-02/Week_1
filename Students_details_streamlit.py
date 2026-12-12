
import streamlit as st
import pandas as pd


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# 2. SESSION STATE INITIALIZATION
# ==========================================

if "students" not in st.session_state:
    st.session_state.students = []


# ==========================================
# 3. GRADE CALCULATION FUNCTION
# ==========================================

def calculate_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 80:
        return "B"

    elif marks >= 70:
        return "C"

    elif marks >= 60:
        return "D"

    else:
        return "F"


# ==========================================
# 4. APPLICATION TITLE
# ==========================================

st.title("🎓 Student Grade Manager")

st.write(
    "Welcome to the Student Grade Manager. "
    "Add students, calculate grades, and view class performance."
)

st.divider()


# ==========================================
# 5. ADD STUDENT FORM
# ==========================================

st.header("➕ Add New Student")

with st.form("student_form", clear_on_submit=True):

    student_name = st.text_input(
        "Student Name",
        placeholder="Enter student name"
    )

    student_marks = st.number_input(
        "Student Marks",
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )

    submit_button = st.form_submit_button(
        "Add Student",
        use_container_width=True
    )

    if submit_button:

        if not student_name.strip():

            st.error("Student name cannot be empty.")

        elif any(
            student["Name"].lower() == student_name.strip().lower()
            for student in st.session_state.students
        ):

            st.warning("This student already exists.")

        else:

            student_grade = calculate_grade(student_marks)

            student = {
                "Name": student_name.strip(),
                "Marks": student_marks,
                "Grade": student_grade
            }

            st.session_state.students.append(student)

            st.success(
                f"{student_name} added successfully! "
                f"Grade: {student_grade}"
            )


st.divider()


# ==========================================
# 6. DISPLAY STUDENT RESULTS
# ==========================================

st.header("📋 Student Results")

if len(st.session_state.students) > 0:

    df = pd.DataFrame(st.session_state.students)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No student records available. Please add a student.")


st.divider()


# ==========================================
# 7. CLASS STATISTICS
# ==========================================

if st.session_state.students:

    st.header("📊 Class Statistics")

    total_students = len(st.session_state.students)

    average_marks = df["Marks"].mean()

    highest_marks = df["Marks"].max()

    lowest_marks = df["Marks"].min()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Students",
        total_students
    )

    col2.metric(
        "Average Marks",
        f"{average_marks:.2f}"
    )

    col3.metric(
        "Highest Marks",
        highest_marks
    )

    col4.metric(
        "Lowest Marks",
        lowest_marks
    )

    st.divider()


# ==========================================
# 8. GRADE DISTRIBUTION
# ==========================================

if st.session_state.students:

    st.header("📈 Grade Distribution")

    grade_counts = (
        df["Grade"]
        .value_counts()
        .reindex(["A", "B", "C", "D", "F"], fill_value=0)
    )

    st.bar_chart(grade_counts)


st.divider()


# ==========================================
# 9. DELETE INDIVIDUAL STUDENT
# ==========================================

st.header("🗑️ Delete Student")

if st.session_state.students:

    student_names = [
        student["Name"]
        for student in st.session_state.students
    ]

    selected_student = st.selectbox(
        "Select Student",
        student_names
    )

    if st.button("Delete Selected Student"):

        st.session_state.students = [
            student
            for student in st.session_state.students
            if student["Name"] != selected_student
        ]

        st.success(
            f"{selected_student} deleted successfully."
        )

        st.rerun()

else:

    st.info("No students available to delete.")


st.divider()


# ==========================================
# 10. CLEAR ALL STUDENT RECORDS
# ==========================================

st.header("⚠️ Reset Student Records")

if st.button(
    "Clear All Students",
    type="secondary"
):

    st.session_state.students = []

    st.success("All student records cleared successfully.")

    st.rerun()


# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.caption(
    "Student Grade Manager | Built using Python, "
    "Streamlit and Pandas"
)
