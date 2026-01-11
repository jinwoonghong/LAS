from typing import TypedDict, Annotated, List
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    topic: str
    messages: Annotated[List, add_messages]
    research_data: List[str]
    draft: str
    review: str
    revision_count: int
