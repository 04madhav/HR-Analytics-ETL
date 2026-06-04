import streamlit as st
import pandas as pd
import sqlite3
import os

st.set_page_config(
    page_title="HR Analytics",
    layout="wide"
)

st.title("Employee Analytics Dashboard")

# Get project root directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

# Database path
db_path = os.path.join(
    BASE_DIR,
    "database",
    "hr_analytics.db"
)

# Debug (remove later)
st.write("Database Path:", db_path)

conn = sqlite3.connect(db_path)

st.write("Database Path:")
st.write(db_path)
cursor = conn.cursor()

cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
""")

st.write("Tables Found:")
st.write(cursor.fetchall())
df = pd.read_sql(
    "SELECT * FROM employee_analytics",
    conn
)

st.subheader("Employee Analytics Data")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Employees", len(df))

with col2:
    st.metric(
        "Avg Rating",
        round(df["Current Employee Rating"].mean(), 2)
    )

with col3:
    st.metric(
        "Avg Engagement",
        round(df["Engagement Score"].mean(), 2)
    )

with col4:
    st.metric(
        "Training Cost",
        f"${df['Training Cost'].sum():,.0f}"
    )


st.dataframe(df)

st.subheader("Employees by Department")

dept_count = (
    df["DepartmentType"]
    .value_counts()
)

st.bar_chart(dept_count)

st.subheader("Employee Ratings")

rating_count = (
    df["Current Employee Rating"]
    .value_counts()
)

st.bar_chart(rating_count)

st.subheader("Average Engagement by Department")

engagement = (
    df.groupby("DepartmentType")
    ["Engagement Score"]
    .mean()
)

st.bar_chart(engagement)

st.subheader("Training Cost by Department")

training = (
    df.groupby("DepartmentType")
    ["Training Cost"]
    .sum()
)

st.bar_chart(training)