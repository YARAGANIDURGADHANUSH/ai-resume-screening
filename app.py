import streamlit as st
import fitz
import os
import pandas as pd

from src.matcher import match_resumes
from src.ranker import rank_candidates
from src.preprocess import clean_text
from src.skill_extractor import extract_skills

st.set_page_config(page_title="AI Resume Screening", layout="wide")

st.title("🚀 AI Resume Screening System")

job_desc = st.text_area("📄 Enter Job Description")

use_dataset = st.checkbox("📂 Use Dataset Resumes (from /data/resumes folder)")

uploaded_files = st.file_uploader("Upload Resumes (PDF/TXT)", accept_multiple_files=True)

# 📄 Extract text
def extract_text(file):
    if file.name.endswith(".txt"):
        return file.read().decode("utf-8", errors="ignore")

    elif file.name.endswith(".pdf"):
        pdf = fitz.open(stream=file.read(), filetype="pdf")
        text = ""
        for page in pdf:
            text += page.get_text()
        return text

    return ""

# 📂 Load dataset resumes
def load_dataset_resumes(folder="data/resumes"):
    resumes = []
    names = []

    if not os.path.exists(folder):
        return [], []

    for file in os.listdir(folder):
        if file.endswith(".txt"):
            with open(os.path.join(folder, file), "r", encoding="utf-8", errors="ignore") as f:
                resumes.append(f.read())
                names.append(file)

    return resumes, names

# 🔍 Analyze
if st.button("Analyze"):

    if not job_desc:
        st.warning("⚠️ Please enter job description")

    else:
        resumes = []
        names = []
        all_skills = []

        # 🔹 Dataset mode
        if use_dataset:
            resumes, names = load_dataset_resumes()

            if not resumes:
                st.error("No dataset resumes found in /data/resumes/")
                st.stop()

        # 🔹 Upload mode
        else:
            if not uploaded_files:
                st.warning("⚠️ Please upload resumes")
                st.stop()

            for file in uploaded_files:
                raw_text = extract_text(file)
                resumes.append(raw_text)
                names.append(file.name)

        # 🔹 Preprocess + skills
        cleaned_resumes = []
        for text in resumes:
            cleaned = clean_text(text)
            cleaned_resumes.append(cleaned)
            all_skills.append(extract_skills(cleaned))

        job_desc_clean = clean_text(job_desc)

        # 🤖 AI Matching
        scores = match_resumes(cleaned_resumes, job_desc_clean)
        ranked = rank_candidates(scores, names)

        # 📊 DataFrame for visualization
        df = pd.DataFrame({
            "Candidate": names,
            "Score": [float(s)*100 for s in scores]
        })

        st.subheader("📊 Candidate Score Visualization")
        st.bar_chart(df.set_index("Candidate"), use_container_width=True)
        # 🏆 Ranking Output
        st.subheader("🏆 Ranked Candidates")

        for i, (name, score) in enumerate(ranked):
            st.markdown(f"### {i+1}. {name}")

            percent = float(score) * 100
            st.write(f"📊 Match Score: {percent:.2f}%")

            # Scoring interpretation
            if percent > 75:
                st.success("Strong Match")
            elif percent > 50:
                st.warning("Moderate Match")
            else:
                st.error("Low Match")

            skills = all_skills[names.index(name)]
            st.write(f"🧠 Skills: {', '.join(skills) if skills else 'None'}")

            st.progress(float(score))
            st.markdown("---")