from langgraph.graph import StateGraph
from core.state import ResponseState
from core.summary import summarize_text
from plugins.validation_plugin import make_validation_node

def build_summary_graph(llm):
    validation_node = make_validation_node(llm)

    graph = StateGraph(ResponseState)

    graph.add_node(
        "summarize",
        lambda s: summarize_text(s,llm)
    )

    graph.add_node(
        "validate",
        validation_node
    )

    graph.add_node("final", lambda s: s)

    graph.set_entry_point("summarize")
    graph.add_edge("summarize", "validate")
    graph.add_edge("validate", "final")
    graph.add_edge("final", "__end__")

    return graph.compile()
