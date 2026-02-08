import requests
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()


# -------------------------
# Graph State (minimal)
# -------------------------
# from typing import TypedDict

# class QAState(TypedDict):
#     query: str
#     response: str
#     validation_traces: dict | None


# -------------------------
# Node 1: Generate
# -------------------------
def generate_node(state, llm):
    result = llm.invoke(state["query"])
    state["response"] = result.content
    return state


# -------------------------
# Node 2: Validate via YOUR API
# -------------------------
# VALIDATION_API = "http://127.0.0.1:8000/validate"
VALIDATION_API = "http://localhost:8000/validate"


def validate_node(state):
    payload = {
        "query": state["query"],
        "response": state["response"],
        "max_iteration": 3
    }
    print("\n🔍 Sending to Validation API...")
    print("Query:", payload["query"])
    print("Raw Response:", payload["response"])

    res = requests.post(VALIDATION_API, json=payload, timeout=30)
    res.raise_for_status()

    data = res.json()

      # ---- PRINT VALIDATION OUTPUT ----
    print("\n🧪 VALIDATION RESULT")
    print("Validated Output:")
    print(data["validated_output"])
    print("Validation Traces:")
    print(data["traces"])
    print("\n✅ Validation Complete\n")

    state["response"] = data["validated_output"]
    state["validation_traces"] = data["traces"]
    return state


# -------------------------
# Node 3: Final
# -------------------------
def final_node(state):
    print("\n✅ FINAL ANSWER:")
    print(state["response"])
    return state


# -------------------------
# Build Graph
# -------------------------
def build_graph(llm):
    graph = StateGraph(dict)

    graph.add_node("generate", lambda s: generate_node(s, llm))
    graph.add_node("validate", validate_node)
    graph.add_node("final", final_node)

    graph.set_entry_point("generate")
    graph.add_edge("generate", "validate")
    graph.add_edge("validate", "final")
    graph.add_edge("final", END)

    return graph.compile()


# -------------------------
# Run
# -------------------------
if __name__ == "__main__":
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    app = build_graph(llm)

    app.invoke({
        "query": "What is RAM?",
        "response": ""
    })
