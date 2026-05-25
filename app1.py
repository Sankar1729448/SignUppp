import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="Student Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------
# TITLE
# --------------------------------

st.title("📊 Student Data Dashboard")

st.write("Data Analysis using Streamlit + Pandas + NumPy + Matplotlib")

# --------------------------------
# GENERATE DATA USING NUMPY
# --------------------------------

np.random.seed(10)

students = 100

names = [f"Student {i}" for i in range(1, students + 1)]

math_marks = np.random.randint(40, 100, students)
science_marks = np.random.randint(35, 100, students)
english_marks = np.random.randint(50, 100, students)

# --------------------------------
# CREATE DATAFRAME USING PANDAS
# --------------------------------

df = pd.DataFrame({
    "Name": names,
    "Math": math_marks,
    "Science": science_marks,
    "English": english_marks
})

# --------------------------------
# ADD TOTAL & AVERAGE
# --------------------------------

df["Total"] = df["Math"] + df["Science"] + df["English"]

df["Average"] = df["Total"] / 3

# --------------------------------
# SHOW DATAFRAME
# --------------------------------

st.subheader("📋 Student Data")

st.dataframe(df)

# --------------------------------
# STATISTICS
# --------------------------------

st.subheader("📈 Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Average Math", round(df["Math"].mean(), 2))

with col2:
    st.metric("Average Science", round(df["Science"].mean(), 2))

with col3:
    st.metric("Average English", round(df["English"].mean(), 2))

# --------------------------------
# MATPLOTLIB CHART
# --------------------------------

st.subheader("📊 Subject Average Chart")

subject_avg = [
    df["Math"].mean(),
    df["Science"].mean(),
    df["English"].mean()
]

subjects = ["Math", "Science", "English"]

fig, ax = plt.subplots()

ax.bar(subjects, subject_avg)

ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_title("Average Subject Marks")

st.pyplot(fig)

# --------------------------------
# TOP STUDENTS
# --------------------------------

st.subheader("🏆 Top 10 Students")

top_students = df.sort_values(
    by="Total",
    ascending=False
).head(10)

st.dataframe(top_students)

# --------------------------------
# SEARCH STUDENT
# --------------------------------

st.subheader("🔍 Search Student")

student_name = st.text_input("Enter Student Name")

if student_name:

    result = df[
        df["Name"].str.contains(
            student_name,
            case=False
        )
    ]

    st.dataframe(result)

# --------------------------------
# FOOTER
# --------------------------------

st.success("Dashboard Created Successfully")