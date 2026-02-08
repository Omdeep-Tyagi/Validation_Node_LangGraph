from langgraph.graph import StateGraph
from core.state import ResponseState
from core.evaluation import evaluate_response
from core.optimization import optimize_response


def route_evaluation(state: ResponseState):
    if state["evaluation"] == "approved" or state["iteration"] >= state["max_iteration"]:
        return "approved"
    return "needs_improvement"


def build_validation_plugin(llm):
    graph = StateGraph(ResponseState)

    graph.add_node("evaluate", lambda s: evaluate_response(s, llm))
    graph.add_node("optimize", lambda s: optimize_response(s, llm))

    graph.set_entry_point("evaluate")

    graph.add_conditional_edges(
        "evaluate",
        route_evaluation,
        {
            "approved": "__end__",
            "needs_improvement": "optimize"
        }
    )

    graph.add_edge("optimize", "evaluate")

    return graph.compile()


# def make_validation_node(llm):
#     validation_app = build_validation_plugin(llm) #Creates a LangGraph subgraph #a complete mini-workflow

#     def validation_node(state):
#         return validation_app.invoke(state)

#     return validation_node


# def make_validation_graph(llm):
#     return build_validation_plugin(llm)

