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

Rules:
- Address the feedback directly
- Correct factual or logical errors
- Do NOT introduce new assumptions or vague contexts
- Be clear, concise, and accurate
- If the original premise is false, correct it explicitly

Rewrite the improved response below:
"""
    )
]


    response = llm.invoke(messages).content
    iteration = state['iteration'] + 1

    print("\n--- OPTIMIZE NODE ---")
    
    print("response of optimize NODE:", response)

    return {'response': response, 'iteration': iteration, 'response_history': [response]}
