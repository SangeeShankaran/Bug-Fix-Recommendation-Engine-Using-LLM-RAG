import streamlit as st
from google import genai
import os
from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
import faiss
from config import GOOGLE_API_KEY
import numpy as np


# Env Setup
client = genai.Client(api_key=GOOGLE_API_KEY)

st.set_page_config(page_title="AI Bug Fix Assistant", layout="centered")
st.title("🐞 AI Bug Fix Recommendation Engine")


# Sample Dataset
bug_data = [
    {"error": "TypeError: unsupported operand type(s)", "solution": "Convert data types before operation"},
    {"error": "IndexError: list index out of range", "solution": "Check list length before accessing index"},
    {"error": "KeyError", "solution": "Check if key exists in dictionary"},
    {"error": "AttributeError", "solution": "Check object attributes"},
    {"error": "ModuleNotFoundError", "solution": "Install missing package using pip"},
    {"error": "SyntaxError", "solution": "Check syntax and brackets"}
]

documents = [
    f"Error: {item['error']} Solution: {item['solution']}"
    for item in bug_data
]


# Vector DB
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(documents).toarray()

index = faiss.IndexFlatL2(X.shape[1])
index.add(X.astype("float32"))

def search(query, k=2):
    query_vec = vectorizer.transform([query]).toarray().astype("float32")
    distances, indices = index.search(query_vec, k)
    return [documents[i] for i in indices[0]]


# Programming Language Detection
def detect_language(error):
    error = error.lower()
    if "typeerror" in error or "indexerror" in error:
        return "Python"
    elif "undefined" in error:
        return "JavaScript"
    else:
        return "General"


# Model
model_name = "gemini-2.5-flash-lite"

# UI Input
user_error = st.text_area("Paste your error message here:")

if st.button("Get Solution"):
    if not user_error:
        st.warning("Please enter an error")
    else:
        context = search(user_error)
        language = detect_language(user_error)

        prompt = f"""
        You are a senior software engineer.

        Error:
        {user_error}

        Language: {language}

        Similar Issues:
        {context}

        Provide:
        - Root Cause
        - Fix
        - Code Example ({language})
        - Prevention Tip
        """

        response = client.models.generate_content(
            model=model_name,
            contents=prompt
        )

        st.subheader("🧠 AI Suggestion")
        st.write(response.text)