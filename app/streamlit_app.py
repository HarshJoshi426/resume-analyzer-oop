from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

import streamlit as st

from services.api_client import APIClient

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and analyze it against a job description.")

# ==================================================
# Resume Upload
# ==================================================

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"],
)

# ==================================================
# Job Description
# ==================================================

job_description = st.text_area(
    "Job Description",
    height=250,
    placeholder="Paste the job description here...",
)

# ==================================================
# Task Selection
# ==================================================

task_options = {
    "Resume Review": "resume_review",
    "Interview Questions": "interview",
}

selected_task = st.selectbox(
    "Choose Analysis",
    list(task_options.keys()),
)

task = task_options[selected_task]

# ==================================================
# Model Selection
# ==================================================

model = st.selectbox(
    "Choose Model",
    [
        "gemini",
    ],
)

# ==================================================
# Analyze Button
# ==================================================

analyze = st.button(
    "Analyze Resume",
    use_container_width=True,
)

st.divider()

# ==================================================
# Button Logic
# ==================================================

if analyze:

    if uploaded_file is None:
        st.error("Please upload a resume.")
        st.stop()

    if not job_description.strip():
        st.error("Please paste a job description.")
        st.stop()

    try:

        client = APIClient()

        with st.spinner("Analyzing resume..."):

            report = client.analyze(
                resume=uploaded_file,
                job_description=job_description,
                task=task,
                model=model,
            )

        st.success("Analysis completed successfully!")

        # ==================================================
        # Report Dashboard
        # ==================================================

        st.header("Resume Analysis")

        st.metric(
            "ATS Score",
            f"{report.ats_score}/100",
        )

        st.progress(report.ats_score / 100)

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Matching Skills")

            for skill in report.matching_skills:
                st.success(skill)

        with col2:

            st.subheader("❌ Missing Skills")

            for skill in report.missing_skills:
                st.error(skill)

        st.subheader("💪 Strengths")

        for strength in report.strengths:
            st.write(f"• {strength}")

        st.subheader("📝 Suggestions")

        for suggestion in report.suggestions:
            st.checkbox(
                suggestion,
                value=False,
            )

    except Exception as e:
        st.error(f"Something went wrong:\n\n{e}")