import streamlit as st

st.set_page_config(
    page_title="CGPA Calculator",
    page_icon="🎓",
    layout="centered"
)

# Grade points
GRADE_POINTS = {
    "S": 10,
    "A": 9,
    "B": 8,
    "C": 7,
    "D": 6,
    "F": 0
}

st.title("🎓 CGPA Calculator")
st.write("Enter the number of subjects obtained in each grade.")

st.divider()

# Grade inputs
st.subheader("📝 Enter Subject Counts")

s = st.number_input(
    "Grade S (10 Points)",
    min_value=0,
    value=0,
    step=1
)

a = st.number_input(
    "Grade A (9 Points)",
    min_value=0,
    value=0,
    step=1
)

b = st.number_input(
    "Grade B (8 Points)",
    min_value=0,
    value=0,
    step=1
)

c = st.number_input(
    "Grade C (7 Points)",
    min_value=0,
    value=0,
    step=1
)

d = st.number_input(
    "Grade D (6 Points)",
    min_value=0,
    value=0,
    step=1
)

f = st.number_input(
    "Grade F (0 Points)",
    min_value=0,
    value=0,
    step=1
)

st.divider()

# Calculate button
if st.button("⚡ Calculate CGPA", use_container_width=True):

    total_subjects = s + a + b + c + d + f

    if total_subjects == 0:
        st.warning("Please enter at least one subject.")
    else:

        total_grade_points = (
            s * 10 +
            a * 9 +
            b * 8 +
            c * 7 +
            d * 6 +
            f * 0
        )

        total_credits = total_subjects * 4

        cgpa = total_grade_points / total_subjects

        st.success("CGPA calculated successfully!")

        st.divider()

        st.subheader("📊 Your Result")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "CGPA",
                f"{cgpa:.2f}"
            )

        with col2:
            st.metric(
                "Total Subjects",
                total_subjects
            )

        with col3:
            st.metric(
                "Total Credits",
                total_credits
            )

        st.divider()

        st.write(
            f"**Total Grade Points:** {total_grade_points}"
        )

        if f > 0:
            st.error("⚠️ You have an F grade.")
        elif cgpa >= 9:
            st.success("🏆 Outstanding Performance")
        elif cgpa >= 8:
            st.success("🌟 Excellent Performance")
        elif cgpa >= 7:
            st.info("👏 Very Good Performance")
        elif cgpa >= 6:
            st.info("📚 Good Performance")
        else:
            st.warning("💪 Keep Improving!")

st.divider()

st.caption(
    "Grade Scale: S=10 | A=9 | B=8 | C=7 | D=6 | F=0 | "
    "Each subject = 4 credits"
)