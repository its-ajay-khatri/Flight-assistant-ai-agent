# app/graph/flight_graph.py

from langgraph.graph import StateGraph
from agents.flight_search import flight_search_agent
from agents.cheapest_agent import cheapest_agent
from agents.fastest_agent import fastest_agent
from agents.decision_agent import decision_agent
from agents.llm_formatter import llm_formatter_agent
from agents.nlp_parser import nlp_parser_agent
from agents.transform_agent import transform_agent
from agents.router_agent import router_agent

def route_decision(state):
    intent = state.get("intent")

    if intent == "flight_search":
        return "nlp"

    if intent == "greeting":
        return "formatter"

    return "formatter"  # out_of_scope also goes here

def build_graph():
    graph = StateGraph(dict)

    graph.add_node("nlp", nlp_parser_agent)
    graph.add_node("transform", transform_agent)
    graph.add_node("search", flight_search_agent)
    graph.add_node("cheap", cheapest_agent)
    graph.add_node("fast", fastest_agent)
    graph.add_node("decision", decision_agent)
    graph.add_node("formatter", llm_formatter_agent)
    graph.add_node("router", router_agent)

    #  ONLY ONE entry point
    # graph.set_entry_point("search")
    # graph.set_entry_point("nlp")
    graph.set_entry_point("router")

    graph.add_conditional_edges(
    "router",
    route_decision,
    {
        "nlp": "nlp",
        "formatter": "formatter"
    }
)

    # ✅ Flow
    graph.add_edge("nlp", "transform")
    graph.add_edge("transform", "search")
    graph.add_edge("search", "cheap")
    graph.add_edge("cheap", "fast")
    graph.add_edge("fast", "decision")
    graph.add_edge("decision", "formatter")

    return graph.compile()