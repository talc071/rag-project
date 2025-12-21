# 💼 AI Career Coach (Local RAG)

**A privacy-focused AI application that helps job seekers tailor their CVs using Local LLMs.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Ollama](https://img.shields.io/badge/AI-Ollama%20(Gemma:2b)-orange)

<br>

![App Dashboard](images/app-dashboard-input.png)

<br>

## 📖 Overview
Finding the perfect job match is hard. This application acts as a personal "Technical Recruiter" running locally on your machine. 
It takes a candidate's CV (PDF) and a Job Description, analyzes the gap, and provides actionable feedback—**without sending any personal data to the cloud.**

## 📸 See it in Action
Here is an example of the analysis output providing a match score and improvement tips:

![Analysis Results](images/analysis-results-demo.png)

## ✨ Features
* **📄 PDF Parsing:** Extracts text automatically from uploaded CVs using `pypdf`.
* **🤖 Local AI Power:** Uses **Ollama** running **Gemma 2B** (Google's lightweight model) for fast, offline inference.
* **⚡ Real-Time Streaming:** Simulates a chat experience with token-by-token streaming.
* **🔒 100% Privacy:** No API keys required, no data leaves your local network.

## 🛠️ Tech Stack
* **Language:** Python 3.12
* **UI Framework:** Streamlit
* **LLM Runner:** Ollama
* **Model:** Gemma:2b (Optimized for speed on CPU)
* **Libraries:** `streamlit`, `ollama`, `pypdf`

## 🚀 How to Run Locally

### Prerequisites
1.  Install [Python 3.12+](https://www.python.org/).
2.  Install [Ollama](https://ollama.com/) and pull the model:
    ```bash
    ollama run gemma:2b
    ```

### Installation
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/talc071/rag-project.git](https://github.com/talc071/rag-project.git)
    cd rag-project
    ```

2.  **Create a Virtual Environment:**
    ```bash
    python -m venv venv
    # Windows:
    .\venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the App:**
    ```bash
    streamlit run app.py
    ```

## 📸 Future Improvements
* Add support for DOCX files.
* Implement "Resume Rewrite" mode where the AI suggests a new phrasing.
* Save analysis history to a local database.

---
*Created by Tal Cohen*