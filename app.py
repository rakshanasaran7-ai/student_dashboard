import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------
# Page Configuration
# -----------------------
st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

# -----------------------
# Title
# -----------------------
st.title("🎓 Student Performance Dashboard")
st.markdown("### Analyze student performance using interactive charts")

# -----------------------
# Load Data
# -----------------------
df = pd.read_csv("student_data.csv")

# -----------------------
# Sidebar
# -----------------------
st.sidebar.header("Dashboard Filters")

dept = st.sidebar.selectbox(
    "Select Department",
    ["All"] + sorted(df["Department"].unique())
)

search = st.sidebar.text_input("Search Student")

if dept != "All":
    df = df[df["Department"] == dept]

if search:
    df = df[df["Name"].str.contains(search, case=False)]

# -----------------------
# KPI Cards
# -----------------------
st.subheader("Overall Statistics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("👨‍🎓 Students", len(df))
c2.metric("📚 Avg Marks", round(df["Marks"].mean(), 2))
c3.metric("📅 Attendance", str(round(df["Attendance"].mean(),2))+" %")
c4.metric("⭐ Avg CGPA", round(df["CGPA"].mean(),2))

st.divider()

# -----------------------
# Student Table
# -----------------------
st.subheader("Student Records")

st.dataframe(df, use_container_width=True)

# Download Button
csv = df.to_csv(index=False)

st.download_button(
    "📥 Download CSV",
    csv,
    "Filtered_Students.csv",
    "text/csv"
)

st.divider()

# -----------------------
# Charts
# -----------------------
col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        df,
        x="Name",
        y="Marks",
        color="Department",
        title="Marks by Student"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig2 = px.pie(
        df,
        names="Department",
        title="Department Distribution"
    )
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

col3, col4 = st.columns(2)

with col3:
    fig3 = px.line(
        df,
        x="Name",
        y="Attendance",
        markers=True,
        title="Attendance"
    )
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    fig4 = px.scatter(
        df,
        x="Marks",
        y="CGPA",
        color="Department",
        size="Attendance",
        hover_name="Name",
        title="Marks vs CGPA"
    )
    st.plotly_chart(fig4, use_container_width=True)

st.divider()

st.success("✅ Dashboard Loaded Successfully")