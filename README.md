# 🚀 AI Resume Screening System

An **AI-powered Resume Screening System** that automatically analyzes, evaluates, and ranks candidate resumes based on their relevance to a given job description.

This project leverages **Natural Language Processing (NLP)** and **BERT-based semantic similarity** to simulate a real-world **Applicant Tracking System (ATS)** used in modern recruitment.

---

## 📌 Project Overview

Recruiters often receive hundreds of resumes for a single job role, making manual screening inefficient and time-consuming.

This system solves that problem by:

* Extracting text from resumes (PDF/TXT)
* Understanding candidate skills using NLP
* Matching resumes with job descriptions
* Ranking candidates based on relevance
* Visualizing results for easy decision-making

---

## 🎯 Key Features

* 📄 **Resume Parsing** (PDF & TXT support)
* 🧠 **NLP-based Text Preprocessing**
* 🔍 **Skill Extraction**
* 🤖 **BERT-based Semantic Matching**
* 🏆 **Candidate Ranking System**
* 📊 **Score Visualization (Bar Chart)**
* 📂 **Dataset + Upload Support**
* 📈 **Resume Scoring System (Strong / Moderate / Low Match)**

---

## 🧰 Tech Stack

### 👨‍💻 Programming Language

* Python

### 🤖 AI / Machine Learning

* Sentence Transformers (BERT-based embeddings)
* Scikit-learn (baseline ML utilities)

### 🧾 NLP

* spaCy
* NLTK

### 📊 Data Processing

* Pandas
* NumPy

### 📄 Resume Parsing

* PyMuPDF

### 🖥️ Frontend

* Streamlit

### 🗂️ Tools

* Git & GitHub
* VS Code

---

## 🏗️ System Architecture

Resumes (PDF/TXT)
⬇
Text Extraction (PyMuPDF)
⬇
Text Preprocessing (NLP)
⬇
Skill Extraction
⬇
BERT Embeddings (Sentence Transformers)
⬇
Similarity Calculation
⬇
Candidate Ranking
⬇
Visualization (Streamlit UI)

---

## 📁 Project Structure

```
ai-resume-screening/
│
├── app.py
├── requirements.txt
│
├── data/
│   └── resumes/
│
└── src/
    ├── preprocess.py
    ├── skill_extractor.py
    ├── matcher.py
    └── ranker.py
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/ai-resume-screening.git
cd ai-resume-screening
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Download NLP Model

```bash
python -m spacy download en_core_web_sm
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 🧪 How to Use

1. Enter a **Job Description**
2. Upload resumes (PDF/TXT) or use dataset folder
3. Click **Analyze**
4. View:

   * Candidate ranking
   * Match scores (%)
   * Skills extracted
   * Visualization chart

---

## 📊 Output Example

* Candidate Ranking (Top to Bottom)
* Match Score (e.g., 78.5%)
* Skill Extraction (Python, ML, AWS, etc.)
* Visual Bar Chart of Scores

---

## 📦 Dataset

* Custom dataset (`data/resumes/`)
* Supports multiple resume files
* Can be extended with Kaggle datasets

---

## 🚀 Future Enhancements

* 🔥 AI-generated candidate insights (LLM)
* 📊 Advanced dashboard (filters, sorting)
* 📑 Experience & education extraction
* 🌐 Deployment (Streamlit Cloud / Render)
* ⚡ Batch processing for large datasets

---

## 📌 Deliverables

* ✔ AI Resume Screening Model
* ✔ Resume Processing Pipeline
* ✔ Candidate Ranking Output
* ✔ Visualization Dashboard
* ✔ GitHub Repository with Code
* ✔ Documentation (README)

---

## 🎥 Demo

> A short demo video showcasing the system functionality should be included during submission.

---

## 🧠 Key Learning Outcomes

* Applied NLP in real-world problem
* Implemented BERT-based semantic similarity
* Built end-to-end AI system
* Developed interactive UI using Streamlit
* Understood ATS-style candidate evaluation

---

## 👨‍💻 Author

**Durga Dhanush Yaragani**

---

## ⭐ Acknowledgements

* Open-source NLP & ML libraries
* Streamlit for rapid UI development
