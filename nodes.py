from state import AgentState
from utils import llm, search_tool
from langchain_core.messages import SystemMessage, HumanMessage

def parse_content(response):
    """Helper to extract text from LLM response"""
    if hasattr(response, 'content'):
        content = response.content
    else:
        content = str(response)
        
    if isinstance(content, list):
        # Handle list of content blocks (e.g. from Gemini)
        text_parts = []
        for part in content:
            if isinstance(part, dict) and 'text' in part:
                text_parts.append(part['text'])
            elif isinstance(part, str):
                text_parts.append(part)
        return "\n".join(text_parts)
    return str(content)

def research_node(state: AgentState):
    """
    Research the topic using Search Tool.
    """
    topic = state['topic']
    print(f"\n--- 🕵️ Researcher: Searching for '{topic}' ---")
    
    # 도구 사용 (실제 또는 Mock)
    try:
        results = search_tool.invoke(topic)
    except Exception as e:
        results = [{"content": f"Search failed: {e}"}]
    
    # 결과 처리 (리스트 형태이므로 내용만 추출)
    # Tavily returns [{'url':..., 'content':...}]
    # DuckDuckGo returns [{'title':..., 'href':..., 'body':...}]
    if isinstance(results, list):
        research_data = []
        for res in results:
            if isinstance(res, dict):
                content = res.get('content') or res.get('body') or str(res)
                research_data.append(content)
            else:
                research_data.append(str(res))
    else:
        research_data = [str(results)]
    
    print(f"\n   🔍 Items found: {len(research_data)}")
    for i, data in enumerate(research_data[:3]):
        print(f"     - Result {i+1}: {data[:100]}...")
    
    return {
        "research_data": research_data,
        "messages": [SystemMessage(content=f"Researched {len(research_data)} items.")]
    }

def writer_node(state: AgentState):
    """
    Write a draft based on research data.
    """
    topic = state['topic']
    rev_count = state.get('revision_count', 0) + 1
    
    print(f"\n╔════════════════════════════════════════╗")
    print(f"║ ✍️ Writer: Writing Draft (Rev {rev_count})     ║")
    print(f"╚════════════════════════════════════════╝")
    
    try:
        research_content = "\n\n".join(state['research_data'])
        
        # Check if there is existing feedback
        current_review = state.get('review')
        
        if current_review:
            print(f"   🔄 Refining draft based on feedback:\n   \"{current_review[:200]}...\"")
            prompt = f"""
            You are an expert technical writer.
            User's topic: {topic}
            
            Previous Draft:
            {state.get('draft')}
            
            Reviewer's Feedback:
            {current_review}
            
            Please rewrite the draft to address the feedback.
            """
        else:
            print(f"   ✨ Creating first draft...")
            prompt = f"""
            You are an expert technical writer.
            User's topic: {topic}
            
            Here is the research data:
            {research_content}
            
            Please write a comprehensive summary/draft about the topic based on the research.
            """
        
        response = llm.invoke([HumanMessage(content=prompt)])
        content = parse_content(response)

        print(f"\n📄 --- Generated Draft Preview ---")
        print(f"{content[:300]}...\n(Total {len(content)} chars)")
        print(f"----------------------------------")
        
        return {
            "draft": content,
            "revision_count": rev_count,
            "messages": [SystemMessage(content="Draft written.")]
        }
    except Exception as e:
        print(f"❌ Writer Error: {e}")
        return {"messages": [SystemMessage(content=f"Error: {e}")]}

def reviewer_node(state: AgentState):
    """
    Review the draft and provide feedback.
    """
    print(f"\n╔════════════════════════════════════════╗")
    print(f"║ ⚖️ Reviewer: Reviewing Draft           ║")
    print(f"╚════════════════════════════════════════╝")
    
    draft = state['draft']
    revision_count = state.get('revision_count', 0)
    
    # Force approval after 2 revisions
    if revision_count > 2:
        print("   ⚠️ Max revisions reached (2). Auto-approving to stop loop.")
        return {"review": None}

    prompt = f"""
    You are a critical editor.
    Review the following draft.
    
    Draft:
    {draft}
    
    If the draft is comprehensive and good, respond with exactly "APPROVE".
    If it needs improvement, provide specific feedback on what is missing or unclear.
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    content = parse_content(response)
    
    if "APPROVE" in content:
        print("   ✅ Draft Approved! Perfect.")
        return {"review": None}
    else:
        print(f"\n📢 --- Reviewer Feedback ---")
        print(f"{content}")
        print(f"----------------------------")
        return {"review": content}
