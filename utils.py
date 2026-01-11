import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults

load_dotenv()

# --- Configuration ---
# ⚠️ 튜토리얼을 위해 기본적으로 Mock 모드를 켭니다. 
# API 키가 준비되면 USE_MOCK = False 로 변경하세요.
# Gemini API Key는 .env에 GOOGLE_API_KEY로 설정해야 합니다.
USE_MOCK = False

if USE_MOCK:
    from langchain_community.llms import FakeListLLM
    from langchain_core.tools import tool

    print("--- ⚠️ MOCK MODE: API Keys are NOT used ---")
    
    # Mock LLM (가짜 응답 생성)
    llm = FakeListLLM(responses=[
        "Here is a draft based on the research. \n\nTitle: AI Agents\n\nAI agents are systems that use LLMs to decide what to do.",
        "Refined draft with more details."
    ])
    
    # Mock Search Tool (가짜 검색 결과)
    @tool
    def search_tool(query: str):
        """Mock search tool"""
        return [{"content": f"Mock result 1 for {query}: LangGraph is a library for building stateful, multi-actor applications with LLMs."},
                {"content": f"Mock result 2 for {query}: It extends LangChain to support cycles."}]

else:
    # Real Mode (Gemini + DuckDuckGo)
    key = os.getenv("GOOGLE_API_KEY")
    if not key:
        raise ValueError("GOOGLE_API_KEY is not set in .env")
    
    # Clean up key (remove whitespace, quotes)
    key = key.strip().replace('"', '').replace("'", "")
    
    print(f"✅ GOOGLE_API_KEY found: {key[:4]}...{key[-4:]} (Len: {len(key)})")

    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain_core.tools import tool
    from duckduckgo_search import DDGS

    print("--- 🌍 REAL MODE: Using Gemini & DuckDuckGo (Custom Tool) ---")
    
    # Google Gemini (Free Tier available)
    # User specified model: gemini-3-flash-preview
    try:
        llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0)
    except Exception as e:
        print(f"❌ Gemini Init Error: {e}")
        llm = None
    
    # Custom DuckDuckGo Search Tool
    @tool
    def search_tool(query: str):
        """Search the web using DuckDuckGo"""
        # DDGS().text() returns a list of dictionaries
        return DDGS().text(query, max_results=3)
