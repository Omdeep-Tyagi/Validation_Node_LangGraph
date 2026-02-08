from pydantic import BaseModel, Field
from typing import TypedDict, List, Literal, Annotated
from langchain_core.messages import SystemMessage, HumanMessage

def optimize_response(state, llm):


    messages = [
    SystemMessage(
        content=(
            "You are a careful optimizer that improves LLM responses "
            "based strictly on feedback. You fix mistakes, remove ambiguity, "
            "and improve clarity without introducing new facts."
        )
    ),
    HumanMessage(
        content=f"""
Improve the response using the feedback below.

Feedback:
"{state['feedback']}"

Original Query:
"{state['query']}"

Previous Response:
"{state['response']}"


Rewrite the response to directly and cleanly answer the original query.

Rules:
- Do NOT mention previous responses
- Do NOT mention evaluation, correction, or mistakes
- Do NOT include meta commentary
- Return ONLY the final answer
"""
    )
]


    response = llm.invoke(messages).content
    iteration = state['iteration'] + 1

    log = f"""
--- OPTIMIZE NODE ---
response of optimize NODE:
{response}
"""

    print("\n--- OPTIMIZE NODE ---")
    
    print("response of optimize NODE:", response)

    return {'response': response, 'iteration': iteration, 'response_history': [response], "logs": [log]}
