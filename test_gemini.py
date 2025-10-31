import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ No API key found. Make sure .env has GEMINI_API_KEY.")
else:
    print("✅ API key loaded!")

    # Configure Gemini
    genai.configure(api_key=api_key)

    # Use the latest available model
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content("Say hello in a fun way!")

    print("Gemini says:", response.text)
