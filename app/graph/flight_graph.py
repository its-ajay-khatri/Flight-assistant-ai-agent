# app/graph/flight_graph.py

from langgraph.graph import StateGraph
from agents.flight_search import flight_search_agent
from agents.cheapest_agent import cheapest_agent
from agents.fastest_agent import fastest_agent
from agents.decision_agent import decision_agent
from agents.llm_formatter import llm_formatter_agent

def build_graph():
    graph = StateGraph(dict)

    graph.add_node("search", flight_search_agent)
    graph.add_node("cheap", cheapest_agent)
    graph.add_node("fast", fastest_agent)
    graph.add_node("decision", decision_agent)
    graph.add_node("formatter", llm_formatter_agent)

    graph.set_entry_point("search")

    # ✅ Sequential flow
    graph.add_edge("search", "cheap")
    graph.add_edge("cheap", "fast")
    graph.add_edge("fast", "decision")

    # update flow
    graph.add_edge("fast", "decision")
    graph.add_edge("decision", "formatter")

    return graph.compile()