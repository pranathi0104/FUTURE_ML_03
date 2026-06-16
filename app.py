import streamlit as st
import pandas as pd
import plotly.express as px
import ast

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Resume Screening System",
    layout="wide"
)

st.markdown("""
<style>

.stMetric {
    background-color: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.15);
}

.card {
    background-color: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.15);
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

ranked_df = pd.read_csv(
    "data/ranked_candidates.csv"
)

# Convert skills column to list
ranked_df["skills"] = ranked_df["skills"].apply(
    lambda x: ast.literal_eval(x)
)

# ---------------- TITLE ----------------

st.title(
    "🤖 AI-Powered Resume Screening & Candidate Ranking System"
)

st.write(
    "Screen, score, and rank candidates using ATS scoring and skill matching."
)

# ---------------- SIDEBAR ----------------

st.sidebar.title(
    "Dashboard Information"
)

st.sidebar.write(
    "Future Interns ML Task 3"
)

st.sidebar.write(
    "Resume Screening System"
)

st.sidebar.write(
    f"Total Resumes: {len(ranked_df)}"
)

st.sidebar.write(
    "Model Components"
)

st.sidebar.write(
    "✅ Skill Extraction"
)

st.sidebar.write(
    "✅ ATS Scoring"
)

st.sidebar.write(
    "✅ Candidate Ranking"
)

# ---------------- KPI CARDS ----------------

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Resumes",
    len(ranked_df)
)

col2.metric(
    "Highest ATS Score",
    f"{ranked_df['ATS Score'].max():.2f}%"
)

col3.metric(
    "Highly Recommended",
    len(
        ranked_df[
            ranked_df["Recommendation"]
            ==
            "Highly Recommended"
        ]
    )
)

st.markdown("---")

# ---------------- JOB DESCRIPTION ----------------

st.subheader(
    "📄 Job Description"
)

job_text = st.text_area(
    "Enter Required Skills",
    value="""
Python
Machine Learning
SQL
Pandas
NumPy
Scikit-learn
Natural Language Processing
Streamlit
""",
    height=200
)

# Extract skills from JD
required_skills = [
    skill.strip().lower()
    for skill in job_text.split("\n")
    if skill.strip()
]

# Calculate skill matches
ranked_df["Skill Match"] = ranked_df["skills"].apply(
    lambda x:
    len(
        set(required_skills)
        &
        set([s.lower() for s in x])
    )
)

ranked_df = ranked_df.sort_values(
    by=[
        "Skill Match",
        "ATS Score"
    ],
    ascending=False
).reset_index(
    drop=True
)

ranked_df["Rank"] = (
    ranked_df.index + 1
)

st.markdown("---")

# ---------------- TOP CANDIDATE ----------------

st.subheader(
    "🏆 Top Candidate"
)

best = ranked_df.iloc[0]

candidate_skills = best["skills"]

col4, col5 = st.columns(2)

with col4:
    st.metric(
        "ATS Score",
        f"{best['ATS Score']:.2f}%"
    )

with col5:
    st.metric(
        "Recommendation",
        best["Recommendation"]
    )

st.markdown(
    f"""
    <div class="card">
        <h4>🛠 Skills Found</h4>
        {", ".join(candidate_skills)}
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------- SKILL GAP ----------------

missing_skills = list(
    set(required_skills)
    -
    set(
        [s.lower() for s in candidate_skills]
    )
)

st.subheader(
    "🎯 Skill Gap Analysis"
)

col6, col7 = st.columns(2)

col6.metric(
    "Skills Found",
    len(candidate_skills)
)

col7.metric(
    "Missing Skills",
    len(missing_skills)
)

st.markdown(
    f"""
    <div class="card">
        <h4>📌 Required Skills</h4>
        {", ".join(required_skills)}
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    f"""
    <div class="card">
        <h4>❌ Missing Skills</h4>
        {", ".join(missing_skills)}
    </div>
    """,
    unsafe_allow_html=True
)

match_percent = (
    (
        len(required_skills)
        -
        len(missing_skills)
    )
    /
    len(required_skills)
) * 100

st.write(
    f"Skill Match: {match_percent:.0f}%"
)

st.progress(
    int(match_percent)
)

st.markdown("---")

# ---------------- TOP RANKINGS ----------------

st.subheader(
    "📊 Top Candidate Rankings"
)

top10 = ranked_df.head(10)

fig1 = px.bar(
    top10,
    x="Rank",
    y="ATS Score",
    title="Top Candidate Rankings"
)

fig1.update_traces(
    marker_line_width=2
)

fig1.update_layout(
    paper_bgcolor="rgba(255,255,255,0.03)",
    plot_bgcolor="rgba(255,255,255,0.03)"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# ---------------- RECOMMENDATIONS ----------------

st.subheader(
    "📊 Candidate Recommendations"
)

top100 = ranked_df.head(100)

recommendation_counts = (
    top100["Recommendation"]
    .value_counts()
    .reset_index()
)

recommendation_counts.columns = [
    "Recommendation",
    "Count"
]

fig2 = px.bar(
    recommendation_counts,
    x="Recommendation",
    y="Count",
    title="Top 100 Candidate Recommendations"
)

fig2.update_traces(
    marker_line_width=2
)

fig2.update_layout(
    paper_bgcolor="rgba(255,255,255,0.03)",
    plot_bgcolor="rgba(255,255,255,0.03)"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ---------------- ATS DISTRIBUTION ----------------

st.subheader(
    "📊 ATS Score Distribution"
)

fig3 = px.histogram(
    top100,
    x="ATS Score",
    nbins=15,
    title="Top 100 ATS Score Distribution"
)

fig3.update_traces(
    marker_line_width=2
)

fig3.update_layout(
    paper_bgcolor="rgba(255,255,255,0.03)",
    plot_bgcolor="rgba(255,255,255,0.03)"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.info(
    "Charts show the top 100 ranked candidates."
)

# ---------------- TABLE ----------------

st.subheader(
    "📋 Candidate Rankings"
)

st.dataframe(
    ranked_df[
        [
            "Rank",
            "Candidate",
            "ATS Score",
            "Recommendation",
            "Skill Match"
        ]
    ].head(20),
    use_container_width=True
)

# ---------------- DOWNLOAD ----------------

csv = ranked_df.to_csv(
    index=False
)

st.download_button(
    "Download Candidate Rankings",
    csv,
    "candidate_rankings.csv",
    "text/csv"
)

# ---------------- PROJECT INFO ----------------

st.markdown("---")

st.markdown("""
<div class="card">
<h4>ℹ Project Information</h4>

This system automatically screens and ranks resumes
based on ATS scores and skill matching against
job requirements.

</div>
""", unsafe_allow_html=True)

st.success(
    "Resume screening completed successfully."
)

st.markdown(
    "Developed by Pranathi | Future Interns ML Task 3"
)