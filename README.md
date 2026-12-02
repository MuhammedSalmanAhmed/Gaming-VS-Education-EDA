# Student Gaming vs Academic Performance – EDA Dashboard

## Project Overview
This project explores the relationship between students' gaming habits and academic performance using Exploratory Data Analysis (EDA). It examines how gaming hours, study time, sleep, attendance, and other lifestyle factors relate to students' grades.

The project also includes an interactive dashboard built with Streamlit to explore the dataset through visualizations and filters.

## Dataset
- **Dataset:** Student Gaming & Academic Performance
- **Original Records:** 8,000
- **Records After Cleaning:** 7,761
- **Features:** 14

## Data Cleaning
The following preprocessing steps were performed:
- Checked for missing values and duplicate records.
- Identified and handled invalid values.
- Removed duplicate student IDs.
- Validated numerical values against acceptable ranges.
- Checked for outliers using the IQR method.

## Exploratory Data Analysis
The analysis includes:
- Distribution of students' grades.
- Gaming genre distribution.
- Gaming hours and academic performance.
- Relationship between study hours and grades.
- Correlation analysis of numerical features.
- Comparison of academic performance across different categories.

## Key Findings
- Average daily gaming time was approximately **4.15 hours**.
- Average daily study time was approximately **5.4 hours**.
- Average sleep duration was approximately **6.47 hours**.
- Gaming hours had a negative correlation with grades (**-0.557**).
- Study hours had a positive correlation with grades (**+0.728**).
- Device usage and addiction score also showed negative correlations with grades.

These findings represent correlations in the dataset and do not establish causation.

## Interactive Dashboard
The project includes a Streamlit dashboard featuring:
- Interactive sidebar filters.
- Key performance indicators.
- Interactive charts and visualizations.
- Correlation heatmap.
- Filtered dataset preview.
- CSV download option.

**Live Dashboard:** https://gaming-vs-education-eda-salman.streamlit.app/

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Google Colab

## Repository Structure
```text
Gaming-VS-Education-EDA/
│
├── app.py
├── requirements.txt
├── Gaming_Academic_Performance_cleaned.csv
└── README.md
```

## How to Run Locally

1. Clone the repository:

```bash
git clone https://github.com/MuhammedSalmanAhmed/Gaming-VS-Education-EDA.git
```

2. Navigate to the project folder:

```bash
cd Gaming-VS-Education-EDA
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the dashboard:

```bash
streamlit run app.py
```

## Conclusion
This project demonstrates how exploratory data analysis can uncover patterns between gaming habits and academic performance. The interactive dashboard makes these insights easier to explore and understand.

---

**Developed as part of a Data Analytics assignment.**
