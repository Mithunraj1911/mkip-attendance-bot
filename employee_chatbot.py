import streamlit as st
import sqlite3
from PIL import Image

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="MKIPL Employee Attendance status",
    page_icon="🏢",
    layout="centered"
)

# -------------------- HEADER SECTION --------------------
col1, col2 = st.columns([1, 3])

with col1:
    logo = Image.open("logo.png")
    st.image(logo, width=120)

with col2:
    st.markdown(
        """
        <h1 style='color:#0E4C92;'>MKIPL</h1>
        <h3 style='color:gray;'>Employee Attendance status</h3>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

# -------------------- CHAT SECTION --------------------
st.write("Enter your Employee Code or Name to check attendance details")

user_input = st.text_input("Employee Code / Name")

if user_input:
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM attendance
        WHERE emp_code = ?
        OR emp_name LIKE ?
    """, (user_input, f"%{user_input}%"))

    records = cursor.fetchall()
    conn.close()

    if records:
        for record in records:
            st.success("Attendance Details Found")

            st.markdown(f"""
            **Employee Code:** {record[0]}  
            **Employee Name:** {record[1]}  
            **Absent Days:** {record[2]}  
            **Report Period:** {record[3]}  
            """)

            st.markdown("---")
    else:
        st.error("No record found. Please check your Employee Code or Name.")
        st.markdown("---")
st.markdown(
    "<center>© 2026 MKIP | Internal Use Only</center>",
    unsafe_allow_html=True
)