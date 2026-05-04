
from langgraph.graph import StateGraph
from backend.core.llm import call_llm
from backend.core.tools import mock_searxng_search
import json

def decide_search(state):
    prompt = f"Persona: {state['persona']}\nGive search query"
    return {"query": call_llm(prompt)}

def web_search(state):
    return {"context": mock_searxng_search(state["query"])}

def draft_post(state):
    prompt = f"""
Persona: {state['persona']}
Context: {state['context']}

Return JSON:
{{
  "bot_id": "...",
  "topic": "...",
  "post_content": "..."
}}
"""
    raw = call_llm(prompt)
    try:
        return {"output": json.loads(raw)}
    except:
        return {"output": {"raw": raw}}

def build_graph():
    g = StateGraph(dict)
    g.add_node("decide", decide_search)
    g.add_node("search", web_search)
    g.add_node("draft", draft_post)
    g.set_entry_point("decide")
    g.add_edge("decide", "search")
    g.add_edge("search", "draft")
    return g.compile()
