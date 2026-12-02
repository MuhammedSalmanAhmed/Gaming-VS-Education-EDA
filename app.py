
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="Student Gaming Analytics",
    page_icon="🎮",
    layout="wide"
)

# Display title immediately
st.title("🎮 Student Gaming & Academic Performance Dashboard")

st.write("Initializing dashboard...")

# Load dataset
try:
    with st.spinner("Loading student dataset..."):
        df = pd.read_csv("Gaming_Academic_Performance_cleaned.csv")

    st.success(f"Dataset loaded successfully: {len(df):,} records")

except Exception as e:
    st.error(f"Dataset loading failed: {e}")
    st.stop()

st.write("Dashboard initialized successfully!")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

gender_options = sorted(df["gender"].unique())
genre_options = sorted(df["gaming_genre"].unique())
stress_options = sorted(df["stress_level"].unique())

selected_gender = st.sidebar.multiselect(
    "Select Gender",
    gender_options,
    default=gender_options
)

selected_genre = st.sidebar.multiselect(
    "Select Gaming Genre",
    genre_options,
    default=genre_options
)

selected_stress = st.sidebar.multiselect(
    "Select Stress Level",
    stress_options,
    default=stress_options
)

# Filter dataset
filtered_df = df[
    (df["gender"].isin(selected_gender)) &
    (df["gaming_genre"].isin(selected_genre)) &
    (df["stress_level"].isin(selected_stress))
]

# Handle empty filters
if filtered_df.empty:
    st.warning("No students match the selected filters.")
    st.stop()

# Key metrics
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Students",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Average Grades",
    f"{filtered_df['grades'].mean():.2f}"
)

col3.metric(
    "Average Gaming Hours",
    f"{filtered_df['gaming_hours'].mean():.2f} hrs"
)

col4.metric(
    "Average Sleep Hours",
    f"{filtered_df['sleep_hours'].mean():.2f} hrs"
)

st.divider()

# Chart 1: Grades distribution
st.subheader("Academic Performance Distribution")

fig1 = px.histogram(
    filtered_df,
    x="grades",
    nbins=30,
    title="Distribution of Student Grades",
    labels={
        "grades": "Student Grades",
        "count": "Number of Students"
    },
    color_discrete_sequence=["#636EFA"]
)

fig1.update_layout(bargap=0.1)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Gaming genre comparison
col1, col2 = st.columns(2)

with col1:
    genre_avg = (
        filtered_df.groupby("gaming_genre", as_index=False)["grades"]
        .mean()
    )

    fig2 = px.bar(
        genre_avg,
        x="gaming_genre",
        y="grades",
        color="gaming_genre",
        title="Average Grades by Gaming Genre",
        labels={
            "gaming_genre": "Gaming Genre",
            "grades": "Average Grades"
        },
        text_auto=".2f"
    )

    st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Gaming hours vs grades
with col2:
    fig3 = px.scatter(
        filtered_df,
        x="gaming_hours",
        y="grades",
        color="gender",
        opacity=0.6,
        title="Gaming Hours vs Academic Performance",
        labels={
            "gaming_hours": "Daily Gaming Hours",
            "grades": "Student Grades"
        },
        hover_data=["study_hours", "sleep_hours"]
    )

    st.plotly_chart(fig3, use_container_width=True)

# Chart 4: Correlation heatmap
st.subheader("Correlation Analysis")

numeric_df = filtered_df.select_dtypes(
    include=np.number
).drop(columns=["student_id"], errors="ignore")

corr = numeric_df.corr()

fig4 = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Correlation Heatmap of Student Variables",
    aspect="auto"
)

st.plotly_chart(fig4, use_container_width=True)

# Additional insights
st.divider()
st.subheader("Quick Insights")

insight1 = filtered_df["gaming_hours"].corr(filtered_df["grades"])
insight2 = filtered_df["study_hours"].corr(filtered_df["grades"])

col1, col2 = st.columns(2)

col1.info(
    f"Gaming Hours vs Grades Correlation: {insight1:.3f}"
)

col2.info(
    f"Study Hours vs Grades Correlation: {insight2:.3f}"
)

# Data preview
with st.expander("View Filtered Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

# Footer
st.divider()
st.caption(
    "Student Gaming Analytics Dashboard | "
    "EDA & Data Visualization Project"
)
