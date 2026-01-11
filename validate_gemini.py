import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

key = os.getenv("GOOGLE_API_KEY")
print(f"Key loaded: {key[:5]}...  (Length: {len(key) if key else 0})")

if not key:
    print("❌ No API Key found")
    exit(1)

print("--- Testing gemini-pro ---")
try:
    llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=key)
    res = llm.invoke("Hello, are you working?")
    print(f"✅ gemini-pro Success: {res.content}")
except Exception as e:
    print(f"❌ gemini-pro Failed: {e}")

print("\n--- Testing gemini-1.5-flash ---")
try:
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=key)
    res = llm.invoke("Hello, are you working?")
    print(f"✅ gemini-1.5-flash Success: {res.content}")
except Exception as e:
    print(f"❌ gemini-1.5-flash Failed: {e}")
