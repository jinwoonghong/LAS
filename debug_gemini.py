import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GOOGLE_API_KEY")

print(f"--- Key Debug Info ---")
if key:
    # 키에 숨겨진 공백이나 특수문자가 있는지 repr()로 확인
    print(f"Raw Key from .env: {repr(key)}")
    clean_key = key.strip().replace('"', '').replace("'", "")
    print(f"Cleaned Key:       {repr(clean_key)}")
    genai.configure(api_key=clean_key)
else:
    print("❌ No GOOGLE_API_KEY found in environment.")
    exit(1)

print("\n--- Listing Available Models ---")
try:
    # 튜닝된 모델이나 사용 가능한 모델 목록 조회
    models = list(genai.list_models())
    available_models = [m.name for m in models if 'generateContent' in m.supported_generation_methods]
    
    if available_models:
        print(f"✅ Success! Found {len(available_models)} models.")
        for name in available_models:
            print(f" - {name}")
    else:
        print("⚠️ Authentication succeeded, but no models found with 'generateContent' capability.")

except Exception as e:
    print(f"❌ API Call Failed: {e}")
    # 에러 상세 내용을 보여줌
    import traceback
    traceback.print_exc()

print("\n--- Direct Generation Test (gemini-1.5-flash) ---")
try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Hello")
    print(f"✅ Generation Success: {response.text}")
except Exception as e:
    print(f"❌ Generation Failed: {e}")
