# 🐞 AI Bug Fix Recommendation Engine (RAG + LLM)

An AI-powered debugging assistant that analyzes error messages and provides root cause analysis, fixes, and code suggestions using Retrieval-Augmented Generation (RAG).

---

## 🚀 Features

- 🧠 Analyze error messages intelligently
- 🔍 Retrieve similar past issues using RAG
- 💡 Generate:
  - Root Cause
  - Fix Steps
  - Code Examples
  - Prevention Tips
- 🌐 Interactive UI using Streamlit
- 🧩 Language detection (Python, JS, SQL)

---

--- 
## 🏗️ Architecture

Error Input

Text Embedding (TF-IDF)

FAISS Vector Search

Retrieve Similar Errors

LLM (Gemini)

Root Cause + Fix + Code

## 🧠 Tech Stack

- **LLM:** Gemini API  
- **RAG:** FAISS (Vector Search)  
- **Embeddings:** TF-IDF (Scikit-learn)  
- **Frontend:** Streamlit  
- **Backend:** Python  

---
## 📦 Installation & Environment Setup

```bash
git clone https://github.com/SangeeShankaran/Bug-Fix-Recommendation-Engine-Using-LLM-RAG.git
pip install -r requirements.txt

Create .env file:
GOOGLE_API_KEY=your_api_key

▶️ To Run Code
streamlit run bug_ui.py
```

## 🎯 Sample Screenshots
![img_2.png](img_2.png)

![img_1.png](img_1.png)



## 🎯 Use Cases
- Developer debugging assistant
- Learning tool for beginners
- Internal engineering productivity tool

## ⚠️ Limitations
- Small dataset (can be expanded)
- TF-IDF lacks deep semantic understanding
- Depends on external LLM API

## 🚀 Future Improvements

- 🔄 **Multi-Modal Support**
  Extend the system to process not only text-based errors but also screenshots, logs, and audio inputs using OCR and speech-to-text models.

- 🤖 **Agentic AI Integration**
  Build an autonomous debugging agent that can:
  - Analyze errors
  - Suggest fixes
  - Apply fixes in code
  - Re-run and validate outputs  
  using agent frameworks like :contentReference[oaicite:0]{index=0} or :contentReference[oaicite:1]{index=1}.

- 🧩 **IDE Integration (VS Code / PyCharm Extension)**
  Develop plugins:
  - To provide real-time debugging suggestions inside the development environment.

- 📂 **Stack Trace & Log Parsing**
  Enhance input processing to handle full stack traces and logs, enabling deeper root cause analysis.

- 🧠 **Learning Feedback Loop**
  Continuously improve recommendations by learning from user feedback and past fixes.

- ⚡ **Real-time Debugging Assistant**
  Integrate with CI/CD pipelines to detect and suggest fixes during build or deployment failures.



---

## 👩‍💻 Author
Sangeetha Sivashankaran
