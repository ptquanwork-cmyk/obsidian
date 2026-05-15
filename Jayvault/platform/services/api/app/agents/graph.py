from __future__ import annotations

from langgraph.graph import END, StateGraph

from app.agents.nodes import classification_node, intake_node, report_node, summarization_node, wiki_node
from app.agents.state import IntelligenceState


def build_intelligence_graph():
    graph = StateGraph(IntelligenceState)
    graph.add_node("intake", intake_node)
    graph.add_node("classify", classification_node)
    graph.add_node("summarize", summarization_node)
    graph.add_node("wiki", wiki_node)
    graph.add_node("report", report_node)

    graph.set_entry_point("intake")
    graph.add_edge("intake", "classify")
    graph.add_edge("classify", "summarize")
    graph.add_edge("summarize", "wiki")
    graph.add_edge("wiki", "report")
    graph.add_edge("report", END)
    return graph.compile()


intelligence_graph = build_intelligence_graph()

