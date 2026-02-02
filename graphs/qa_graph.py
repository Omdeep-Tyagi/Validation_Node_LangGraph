from langgraph.graph import StateGraph
from core.state import ResponseState
from core.generation import generate_response
from plugins.validation_plugin import make_validation_node

def build_qa_graph(llm):
    validation_node = make_validation_node(llm)  #preparing validation node

    graph = StateGraph(ResponseState)

    graph.add_node("generate", lambda s: generate_response(s, llm))
    graph.add_node("validate", validation_node)
    graph.add_node("final", lambda s: s)

    graph.set_entry_point("generate")
    graph.add_edge("generate", "validate")
    graph.add_edge("validate", "final")
    graph.add_edge("final", "__end__")

    return graph.compile()
