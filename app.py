from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ------------------------------------------------------------
# Page setup
# ------------------------------------------------------------
st.set_page_config(
    page_title="Student Gaming Analytics",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_FILE = Path(__file__).resolve().parent / "Gaming_Academic_Performance_cleaned.csv"

REQUIRED_COLUMNS = [
    "student_id", "age", "gender", "gaming_hours", "study_hours",
    "sleep_hours", "attendance", "gaming_genre", "social_activity",
    "device_usage", "reaction_time_ms", "addiction_score",
    "stress_level", "grades",
]


# ------------------------------------------------------------
# Load and validate data
# ------------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_data(file_path):
    data = pd.read_csv(file_path, low_memory=False)

    missing = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    numeric_columns = [
        "age", "gaming_hours", "study_hours", "sleep_hours", "attendance",
        "social_activity", "device_usage", "reaction_time_ms",
        "addiction_score", "grades",
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.dropna(subset=[
        "gender", "gaming_genre", "stress_level", "gaming_hours",
        "study_hours", "sleep_hours", "grades"
    ])

    for column in ["gender", "gaming_genre", "stress_level"]:
        data[column] = data[column].astype(str).str.strip()

    return data


st.title("🎮 Student Gaming & Academic Performance")

st.write(
    "An interactive dashboard exploring how gaming habits, study routines, "
    "sleep, and lifestyle factors relate to student academic performance."
)

if not DATA_FILE.exists():
    st.error("The dataset file was not found.")
    st.write("Expected file:", str(DATA_FILE))
    st.info(
        "Upload Gaming_Academic_Performance_cleaned.csv to the same "
        "GitHub repository folder as app.py."
    )
    st.stop()

try:
    df = load_data(str(DATA_FILE))
except Exception as error:
    st.error("The dataset could not be loaded.")
    st.exception(error)
    st.stop()

if df.empty:
    st.error("The dataset loaded, but no usable rows were found.")
    st.stop()

st.caption(
    f"Dataset loaded successfully · {len(df):,} records · {len(df.columns)} columns"
)


# ------------------------------------------------------------
# Sidebar filters
# ------------------------------------------------------------
st.sidebar.title("Dashboard Filters")
st.sidebar.caption("Choose values to filter the dashboard.")

gender_values = sorted(df["gender"].dropna().unique().tolist())
genre_values = sorted(df["gaming_genre"].dropna().unique().tolist())
stress_values = sorted(df["stress_level"].dropna().unique().tolist())

selected_gender = st.sidebar.multiselect(
    "Gender", gender_values, default=gender_values
)

selected_genre = st.sidebar.multiselect(
    "Gaming Genre", genre_values, default=genre_values
)

selected_stress = st.sidebar.multiselect(
    "Stress Level", stress_values, default=stress_values
)

filtered = df[
    df["gender"].isin(selected_gender)
    & df["gaming_genre"].isin(selected_genre)
    & df["stress_level"].isin(selected_stress)
].copy()

if filtered.empty:
    st.warning("No records match these filters. Select at least one value in each filter.")
    st.stop()


# ------------------------------------------------------------
# KPI cards
# ------------------------------------------------------------
st.subheader("Key Performance Indicators")

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Students", f"{len(filtered):,}")
k2.metric("Average Grades", f"{filtered['grades'].mean():.2f}")
k3.metric("Daily Gaming", f"{filtered['gaming_hours'].mean():.2f} hrs")
k4.metric("Daily Sleep", f"{filtered['sleep_hours'].mean():.2f} hrs")

st.divider()


# ------------------------------------------------------------
# Grade distribution
# ------------------------------------------------------------
st.subheader("Academic Performance Distribution")

grade_fig = px.histogram(
    filtered,
    x="grades",
    nbins=30,
    title="Distribution of Student Grades",
    labels={
        "grades": "Grade",
        "count": "Number of Students"
    },
    color_discrete_sequence=["#5271FF"],
)

grade_fig.update_layout(
    template="plotly_white",
    bargap=0.08,
    height=380,
)

st.plotly_chart(grade_fig, use_container_width=True)


# ------------------------------------------------------------
# Gaming patterns and grades
# ------------------------------------------------------------
left, right = st.columns(2)

with left:
    genre_means = (
        filtered.groupby("gaming_genre", as_index=False)["grades"]
        .mean()
        .sort_values("grades", ascending=False)
    )

    genre_fig = px.bar(
        genre_means,
        x="gaming_genre",
        y="grades",
        color="gaming_genre",
        title="Average Grades by Gaming Genre",
        labels={
            "gaming_genre": "Gaming Genre",
            "grades": "Average Grade"
        },
        text="grades",
    )

    genre_fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )

    genre_fig.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_range=[0, 110],
        height=390,
    )

    st.plotly_chart(genre_fig, use_container_width=True)

with right:
    scatter_fig = px.scatter(
        filtered,
        x="gaming_hours",
        y="grades",
        color="gender",
        opacity=0.65,
        title="Daily Gaming Hours vs Grades",
        labels={
            "gaming_hours": "Daily Gaming Hours",
            "grades": "Grade",
            "gender": "Gender",
        },
        hover_data=[
            "study_hours",
            "sleep_hours",
            "gaming_genre"
        ],
    )

    scatter_fig.update_layout(
        template="plotly_white",
        height=390,
    )

    st.plotly_chart(scatter_fig, use_container_width=True)


# ------------------------------------------------------------
# Correlation analysis
# ------------------------------------------------------------
st.subheader("Correlation Analysis")

numeric = filtered.select_dtypes(include="number").drop(
    columns=["student_id"],
    errors="ignore"
)

numeric = numeric.dropna(axis=1, how="all")

if numeric.shape[1] >= 2:
    correlation = numeric.corr()

    heatmap = go.Figure(
        data=go.Heatmap(
            z=correlation.values,
            x=correlation.columns.tolist(),
            y=correlation.index.tolist(),
            zmin=-1,
            zmax=1,
            colorscale="RdBu",
            text=correlation.round(2).values,
            texttemplate="%{text}",
            hovertemplate="%{y} vs %{x}: %{z:.2f}<extra></extra>",
            colorbar=dict(title="Correlation"),
        )
    )

    heatmap.update_layout(
        title="Correlation Between Numerical Variables",
        template="plotly_white",
        height=620,
    )

    st.plotly_chart(heatmap, use_container_width=True)

    if "grades" in correlation.columns:
        grade_corr = correlation["grades"].drop("grades").sort_values()

        if not grade_corr.empty:
            low, high = st.columns(2)

            low.metric(
                "Strongest Negative Relationship",
                grade_corr.index[0].replace("_", " ").title(),
                f"{grade_corr.iloc[0]:.3f}",
            )

            high.metric(
                "Strongest Positive Relationship",
                grade_corr.index[-1].replace("_", " ").title(),
                f"{grade_corr.iloc[-1]:.3f}",
            )
else:
    st.info("Not enough numerical columns are available for correlation analysis.")


# ------------------------------------------------------------
# Additional insights
# ------------------------------------------------------------
st.subheader("Additional Insights")

a, b = st.columns(2)

with a:
    stress_means = (
        filtered.groupby("stress_level", as_index=False)["grades"]
        .mean()
        .sort_values("grades", ascending=False)
    )

    stress_fig = px.bar(
        stress_means,
        x="stress_level",
        y="grades",
        color="stress_level",
        title="Average Grades by Stress Level",
        labels={
            "stress_level": "Stress Level",
            "grades": "Average Grade"
        },
        text="grades",
    )

    stress_fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )

    stress_fig.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_range=[0, 110],
        height=360,
    )

    st.plotly_chart(stress_fig, use_container_width=True)

with b:
    study_fig = px.scatter(
        filtered,
        x="study_hours",
        y="grades",
        color="stress_level",
        opacity=0.65,
        title="Study Hours vs Grades",
        labels={
            "study_hours": "Daily Study Hours",
            "grades": "Grade",
            "stress_level": "Stress Level",
        },
    )

    study_fig.update_layout(
        template="plotly_white",
        height=360,
    )

    st.plotly_chart(study_fig, use_container_width=True)


# ------------------------------------------------------------
# Filtered dataset preview
# ------------------------------------------------------------
with st.expander("View Filtered Dataset"):
    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Filtered Data as CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="filtered_gaming_academic_data.csv",
        mime="text/csv",
    )


st.divider()

st.caption("Student Gaming Analytics Dashboard | EDA & Data Visualization Project")
