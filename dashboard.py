import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------
# Page Config
# -------------------------

st.set_page_config(
    page_title="Data Job Market Analytics",
    layout="wide"
)

st.title("Data Job Market Analytics Dashboard")

# -------------------------
# Load Data
# -------------------------

df = pd.read_csv("data/ds_salaries.csv")

# -------------------------
# Clean Data
# -------------------------

experience_map = {
    "EN":"Entry Level",
    "MI":"Mid Level",
    "SE":"Senior",
    "EX":"Executive"
}

df["experience_level"] = df["experience_level"].map(experience_map)

# -------------------------
# KPI Metrics
# -------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Total Jobs", len(df))

col2.metric("Average Salary", f"${int(df['salary_in_usd'].mean())}")

remote_percent = int((df["remote_ratio"] == 100).mean() * 100)

col3.metric("Remote Jobs (%)", f"{remote_percent}%")

st.divider()

# -------------------------
# Sidebar Filters
# -------------------------

st.sidebar.header("Filters")

experience = st.sidebar.multiselect(
    "Experience Level",
    options=df["experience_level"].unique(),
    default=df["experience_level"].unique()
)

location = st.sidebar.multiselect(
    "Company Location",
    options=df["company_location"].unique(),
    default=df["company_location"].unique()
)

filtered_df = df[
    (df["experience_level"].isin(experience)) &
    (df["company_location"].isin(location))
]

# -------------------------
# Salary Distribution
# -------------------------

st.subheader("Salary Distribution")

fig = px.histogram(
    filtered_df,
    x="salary_in_usd",
    nbins=40,
    title="Salary Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------
# Salary by Experience
# -------------------------

st.subheader("Average Salary by Experience Level")

salary_exp = filtered_df.groupby("experience_level")["salary_in_usd"].mean().reset_index()

fig2 = px.bar(
    salary_exp,
    x="experience_level",
    y="salary_in_usd",
    title="Salary by Experience Level"
)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------
# Top Job Titles
# -------------------------

st.subheader("Most Common Job Titles")

top_roles = filtered_df["job_title"].value_counts().head(10).reset_index()

top_roles.columns = ["job_title","count"]

fig3 = px.bar(
    top_roles,
    x="job_title",
    y="count",
    title="Top Data Job Roles"
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------
# Remote Work Distribution
# -------------------------

st.subheader("Remote Work Distribution")

remote = filtered_df["remote_ratio"].value_counts().reset_index()

remote.columns = ["remote_ratio","count"]

fig4 = px.pie(
    remote,
    names="remote_ratio",
    values="count",
    title="Remote Job Distribution"
)

st.plotly_chart(fig4, use_container_width=True)

# -------------------------
# Top Hiring Countries
# -------------------------

st.subheader("Top Hiring Countries")

jobs_country = filtered_df["company_location"].value_counts().head(10).reset_index()

jobs_country.columns = ["country","jobs"]

fig5 = px.bar(
    jobs_country,
    x="country",
    y="jobs",
    title="Top Hiring Countries"
)

st.plotly_chart(fig5, use_container_width=True)