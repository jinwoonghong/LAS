import os

print("--- Checking Environment Variables ---")

keys_to_check = [
    "GOOGLE_API_KEY",
    "GEMINI_API_KEY",
    "ANTIGRAVITY_API_KEY",
    "OPENAI_API_KEY"
]

found = False
for key in keys_to_check:
    val = os.getenv(key)
    if val:
        print(f"✅ Found {key}: {val[:5]}... (Len: {len(val)})")
        found = True
    else:
        print(f"❌ {key} not found")

if not found:
    print("\nNo relevant API keys found in system environment variables.")
    print("Please explicitly set GOOGLE_API_KEY in .env file.")
else:
    print("\nAPI Key found! You might not need .env file.")
