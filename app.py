import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
data = pd.read_csv("students.csv")

subjects = ["Maths", "Science", "English", "Computer"]

# Calculate performance
data["Total"] = data[subjects].sum(axis=1)
data["Average"] = data[subjects].mean(axis=1)
data["Percentage"] = (data["Total"] / 400) * 100

data["Result"] = data[subjects].ge(35).all(axis=1)
data["Result"] = data["Result"].map({
    True: "PASS",
    False: "FAIL"
})

# Dashboard heading
st.title("📊 Student Performance Analysis")
st.write("Interactive Student Data Analytics Dashboard")

st.divider()

# Dashboard metrics
total_students = len(data)
pass_count = (data["Result"] == "PASS").sum()
fail_count = (data["Result"] == "FAIL").sum()
average_marks = data["Average"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("Passed Students", pass_count)
col3.metric("Failed Students", fail_count)
col4.metric("Class Average", round(average_marks, 2))

st.divider()

# Student dataset
st.subheader("Student Details")
st.dataframe(data, use_container_width=True)

# Subject-wise average chart
st.subheader("Subject-wise Average Marks")

subject_average = data[subjects].mean()

fig1, ax1 = plt.subplots()
subject_average.plot(kind="bar", ax=ax1)

ax1.set_ylabel("Average Marks")
ax1.set_xlabel("Subjects")
ax1.set_title("Subject Performance")

st.pyplot(fig1)

# Pass and fail chart
st.subheader("Pass and Fail Analysis")

result_count = data["Result"].value_counts()

fig2, ax2 = plt.subplots()
result_count.plot(kind="pie", autopct="%1.1f%%", ax=ax2)

ax2.set_ylabel("")

st.pyplot(fig2)

# Student-wise performance
st.subheader("Student-wise Total Marks")

fig3, ax3 = plt.subplots()

ax3.bar(data["Name"], data["Total"])
ax3.set_ylim(0, 400)
ax3.set_ylabel("Total Marks")
ax3.set_xlabel("Students")
ax3.set_title("Student Performance Comparison")

plt.xticks(rotation=45)

st.pyplot(fig3)

# Highest performer
st.subheader("Top Performing Student")

top_student = data.loc[data["Total"].idxmax()]

st.success(
    f"Topper: {top_student['Name']} | "
    f"Total Marks: {top_student['Total']}"
)

st.caption("Student Performance Analysis - Python Data Analytics Project")