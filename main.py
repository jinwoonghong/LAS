from langgraph.graph import StateGraph, END
from state import AgentState
from nodes import research_node, writer_node, reviewer_node
import os

def should_continue(state: AgentState):
    """
    Decide whether to continue reviewing or end.
    """
    review = state.get('review')
    if review:
        return "writer" # Feedback exists, revise
    return END # No feedback (Approved), end

def main():
    # 1. Initialize Graph
    workflow = StateGraph(AgentState)

    # 2. Add Nodes
    workflow.add_node("researcher", research_node)
    workflow.add_node("writer", writer_node)
    workflow.add_node("reviewer", reviewer_node)

    # 3. Define Edges
    workflow.set_entry_point("researcher")
    workflow.add_edge("researcher", "writer")
    workflow.add_edge("writer", "reviewer")
    
    # Conditional Edge
    workflow.add_conditional_edges(
        "reviewer",
        should_continue,
        {
            "writer": "writer",
            END: END
        }
    )

    # 4. Compile
    app = workflow.compile()

    # 5. Execute
    topic = "LangGraph vs n8n"
    print(f"🚀 Starting process for topic: {topic}")
    
    inputs = {"topic": topic}
    
    # stream() or invoke()
    # stream() or invoke()
    final_draft = None
    final_rev_count = 0
    
    try:
        # Increase recursion limit just in case
        for output in app.stream(inputs, {"recursion_limit": 50}):
            for key, value in output.items():
                print(f"Finished Node: {key}")
                # draft가 있는 경우(writer output)에만 업데이트
                if 'draft' in value:
                    final_draft = value['draft']
                    final_rev_count = value.get('revision_count', 0)
    except Exception as e:
        print(f"\n❌ Execution Error or Interrupted: {e}")
    finally:
        # 6. Final Result (Save whatever we have)
        if final_draft:
            print("\n" + "="*50)
            print("📝 FINAL RESEARCH REPORT (Saved)")
            print(f"(Revisions: {final_rev_count})")
            print("="*50)
            # Preview only first 500 chars to avoid console spam
            print(final_draft[:500] + "...\n[Content Truncated]") 
            print("="*50 + "\n")
            
            # Save to file
            with open("final_report.md", "w", encoding="utf-8") as f:
                f.write(f"# Final Research Report\n")
                f.write(f"Topic: {topic}\n")
                f.write(f"Revisions: {final_rev_count}\n\n")
                f.write(final_draft)
            print(f"💾 Report saved to: {os.path.abspath('final_report.md')}")
        else:
            print("\n⚠️ No draft was generated.")

if __name__ == "__main__":
    main()
