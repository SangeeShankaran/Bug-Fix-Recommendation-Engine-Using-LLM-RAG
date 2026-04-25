from sklearn.feature_extraction.text import TfidfVectorizer
import faiss
import numpy as np
from google import genai
import os
from config import GOOGLE_API_KEY


bug_data = [
    {
        "error": "TypeError: unsupported operand type(s) for +",
        "solution": "Convert data types before performing addition"
    },
    {
        "error": "IndexError: list index out of range",
        "solution": "Check list length before accessing index"
    },
    {
        "error": "KeyError: 'key'",
        "solution": "Ensure the key exists before accessing dictionary"
    },
    {
        "error": "AttributeError: object has no attribute",
        "solution": "Check object properties and method names"
    },
    {
        "error": "ModuleNotFoundError: No module named",
        "solution": "Install missing package using pip"
    },
    {
        "error": "NullPointerException",
        "solution": "Check for null values before accessing object"
    },
    {
        "error": "SyntaxError: invalid syntax",
        "solution": "Check for missing brackets or incorrect syntax"
    }
]

documents = [
    f"Error: {item['error']} Solution: {item['solution']}"
    for item in bug_data
]


vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(documents).toarray()

index = faiss.IndexFlatL2(X.shape[1])
index.add(X.astype("float32"))

def search(query, k=2):
    query_vec = vectorizer.transform([query]).toarray().astype("float32")
    distances, indices = index.search(query_vec, k)
    return [documents[i] for i in indices[0]]


client = genai.Client(api_key=GOOGLE_API_KEY)

model_name = "gemini-2.5-flash-lite"

def get_fix(error_input):
    context = search(error_input)
    language = detect_language(error_input)

    prompt = f"""
    You are a senior software engineer.

    Error:
    {error_input}

    Detected Language: {language}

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

    return response.text

def detect_language(error):
    error = error.lower()

    if "typeerror" in error or "indexerror" in error or "keyerror" in error:
        return "Python"
    elif "undefined" in error or "not a function" in error:
        return "JavaScript"
    elif "sql" in error or "syntax error near" in error:
        return "SQL"
    else:
        return "General"


if __name__ == "__main__":
    user_error = input("Enter error: ")
    result = get_fix(user_error)

    print("\n----- AI FIX -----\n")
    print(result)