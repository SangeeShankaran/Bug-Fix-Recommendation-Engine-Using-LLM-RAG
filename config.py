import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

print("DEBUG KEY:", GOOGLE_API_KEY)  # temporary check