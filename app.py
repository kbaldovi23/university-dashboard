import streamlit as st
import pandas as pd
import plotly.express as px

# Leer dataset
df = pd.read_csv("university_student_data.csv")

# Título
st.title("University Student Dashboard")

# =========================
# FILTRO DE AÑO
# =========================

selected_year = st.selectbox(
    "Select Year",
    df["Year"].unique()
)

# Filtrar datos
filtered_df = df[df["Year"] == selected_year]

# =========================
# KPI
# =========================

avg_retention = filtered_df["Retention Rate (%)"].mean()

st.metric(
    "Average Retention Rate",
    f"{avg_retention:.2f}%"
)

# =========================
# LINE CHART
# =========================

retention = df.groupby("Year")["Retention Rate (%)"].mean().reset_index()

fig1 = px.line(
    retention,
    x="Year",
    y="Retention Rate (%)",
    markers=True,
    title="Retention Rate Over Time"
)

st.plotly_chart(fig1)

# =========================
# BAR CHART
# =========================

satisfaction = df.groupby("Year")["Student Satisfaction (%)"].mean().reset_index()

fig2 = px.bar(
    satisfaction,
    x="Year",
    y="Student Satisfaction (%)",
    title="Student Satisfaction by Year"
)

st.plotly_chart(fig2)

# =========================
# PIE CHART
# =========================

departments = {
    "Engineering": filtered_df["Engineering Enrolled"].sum(),
    "Business": filtered_df["Business Enrolled"].sum(),
    "Arts": filtered_df["Arts Enrolled"].sum(),
    "Science": filtered_df["Science Enrolled"].sum()
}

dept_df = pd.DataFrame({
    "Department": departments.keys(),
    "Students": departments.values()
})

fig3 = px.pie(
    dept_df,
    names="Department",
    values="Students",
    title="Enrollment by Department"
)

st.plotly_chart(fig3)