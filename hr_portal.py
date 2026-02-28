import streamlit as st
import pandas as pd
import sqlite3
import re

st.title("HR Centralized Attendance Upload")

uploaded_file = st.file_uploader("Upload Absent Report", type=["xlsx"])

if uploaded_file:
    # Read first row for report title
    raw_df = pd.read_excel(uploaded_file, header=None)
    report_title = raw_df.iloc[0, 0]

    period_match = re.search(r'\((.*?)\)', report_title)
    report_period = period_match.group(1) if period_match else "Unknown"

    # Read actual table
    df = pd.read_excel(uploaded_file, skiprows=1)

    # Connect to database
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            emp_code TEXT,
            emp_name TEXT,
            absent REAL,
            report_period TEXT
        )
    """)

    # Clear old records
    cursor.execute("DELETE FROM attendance")

    # Insert new records
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO attendance VALUES (?, ?, ?, ?)
        """, (
            str(row['EMP-CD']),
            row['EMP-NAME'],
            row['ABSENT'],
            report_period
        ))

    conn.commit()
    conn.close()

    st.success("Attendance data uploaded successfully!")