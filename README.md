# 🤖 AI-Powered Resume Screening & Candidate Ranking System

## 📌 Overview

The AI-Powered Resume Screening & Candidate Ranking System is an NLP-based Applicant Tracking System (ATS) designed to automate the process of screening and ranking resumes based on job requirements. The system extracts candidate skills, compares them with required job skills, calculates ATS scores, identifies skill gaps, and ranks candidates accordingly.

The project aims to reduce manual effort in resume screening and assist recruiters in making faster, data-driven hiring decisions.

---

## ✨ Features

* Resume text preprocessing and cleaning
* Skill extraction from resumes
* Dynamic job description input
* ATS score calculation and candidate ranking
* Skill gap analysis
* Top candidate identification
* Interactive Streamlit dashboard
* Recommendation categories:

  * ⭐ Highly Recommended
  * ✅ Recommended
  * ⚠ Consider
  * ❌ Not Recommended
* Downloadable candidate rankings in CSV format

---

## 🛠️ Tech Stack

**Programming Language**

* Python

**Libraries & Frameworks**

* Pandas
* NumPy
* Scikit-learn
* Plotly
* Streamlit

**Development Tools**

* Jupyter Notebook
* Visual Studio Code
* Git & GitHub

---

## 📂 Dataset

Dataset Used: Kaggle Resume Dataset

Dataset contains:

* Resume Text
* Resume Categories
* Candidate Information

Total Resumes: **2,484**

---

## ⚙️ Project Workflow

1. Load and preprocess resume data.
2. Clean and normalize resume text.
3. Extract candidate skills.
4. Accept job requirements through the dashboard.
5. Match candidate skills with required skills.
6. Calculate ATS scores.
7. Rank candidates based on ATS score and skill matching.
8. Identify missing skills and generate recommendations.
9. Visualize results using an interactive dashboard.

---

## 📊 Dashboard Features

* Dashboard Information Sidebar
* KPI Cards
* Dynamic Job Description Input
* Top Candidate Section
* Skill Gap Analysis
* Top Candidate Rankings Chart
* Recommendation Distribution Chart
* ATS Score Distribution Chart
* Candidate Ranking Table
* Download Candidate Rankings

---

## 📈 Results

* Successfully screened and ranked resumes based on job requirements.
* Generated ATS scores and recommendation categories.
* Performed dynamic skill matching and skill gap analysis.
* Developed an interactive dashboard for resume analytics and candidate evaluation.

---

## 📁 Project Structure

FUTURE_ML_03

├── app.py

├── requirements.txt

├── README.md

├── data/
│ ├── Resume.csv
│ ├── ranked_candidates.csv
│ └── top_candidates.csv

├── notebook/
│ └── Resume_Screening.ipynb

├── images/
│ ├── dashboard_home.png
│ ├── skill_gap.png
│ ├── ranking_chart.png
│ ├── recommendations.png
│ └── rankings_table.png

└── report/
└── task3_report.docx

---

## 🚀 Installation

```bash
git clone <your-github-repository-link>

cd FUTURE_ML_03

pip install -r requirements.txt

streamlit run app.py
```

---

## 🎯 Future Enhancements

* Resume PDF Upload
* Job Description File Upload
* Semantic Similarity using Sentence Transformers
* AI-generated Candidate Summaries
* PDF Report Generation
* Recruiter Feedback Integration

---

## 👩‍💻 Developed By

**Korupolu Pranathi**

B.Tech Computer Science Engineering Student
Vignan's Institute of Information Technology, Visakhapatnam

Future Interns – Machine Learning Task 3

---

⭐ If you found this project useful, please consider giving it a star on GitHub.
