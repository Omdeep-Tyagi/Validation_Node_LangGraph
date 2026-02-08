from pydantic import BaseModel, Field
from typing import TypedDict, List, Literal, Annotated
from langchain_core.messages import SystemMessage, HumanMessage

# class ResponseEvaluation(BaseModel):
#     evaluation: Literal["approved", "needs_improvement"] = Field(..., description="Final evaluation result.")
#     feedback: str = Field(..., description="feedback for the tweet.")




def evaluate_response(state, llm):
    # #cannot work this way with hugging face 
    # structured_evaluator_llm = llm.with_structured_output(ResponseEvaluation)
    
    messages = [
    SystemMessage(
        content=(
            "You are a strict, no-nonsense LLM output evaluator. "
            "You do not get impressed by confident language or vague explanations. "
            "Your job is to judge correctness, clarity, and reasoning quality."
        )
    ),
    HumanMessage(
        content=f"""
Evaluate the following LLM response.

Original Query:
"{state['query']}"

LLM Response:
"{state['response']}"

Evaluate the response using the criteria below:

1. Factual Correctness – Are the facts accurate under standard, widely accepted definitions?
2. Logical Consistency – Does the reasoning make sense without contradictions?
3. Completeness – Does the response sufficiently address the query?
4. Hallucination Risk – Does it invent facts, misuse concepts, or make unsupported claims?
5. Clarity – Is the explanation clear and understandable?

Auto-reject if:
- The response is factually incorrect under standard definitions
- It uses vague justifications like “in some contexts” or “certain systems” without naming accepted standards
- It confidently explains something that is logically or scientifically impossible
- It avoids answering by bluffing, hedging, or shifting definitions
- It introduces misleading nuance to sound correct

Guidelines:
- If the question has a false premise and the response correctly challenges it, that is acceptable
- If the response depends on time-sensitive or real-world current information, note the limitation clearly
- Judge the response, not the intent

### Respond ONLY in the following structured format:
- evaluation: "approved" or "needs_improvement"
- feedback: One short paragraph explaining exactly why
"""
    )
]


  

    # response = llm.invoke(messages)
    raw = llm.invoke(messages).content.strip().lower()

    evaluation = "needs_improvement"
    feedback = raw

    if "evaluation:" in raw:
        if "approved" in raw:
            evaluation = "approved"
        else:
            evaluation = "needs_improvement"
    
    print("\n--- evaluation NODE ---")
    print("Response of evaluation NODE:", evaluation)
    print("Feedback of evaluation NODE:", feedback)

    log = f"""
--- evaluation NODE ---
Response of evaluation NODE: {evaluation}
Feedback of evaluation NODE:
{feedback}
"""

    updates = {
    "evaluation": evaluation,
    "feedback": feedback,
    "feedback_history": [feedback],
    "logs": [log]
}

    # 🔑 Only set validated_output when approved
    if evaluation == "approved":
        updates["validated_output"] = state["response"]

    return updates




    

    # return {'evaluation':response.evaluation, 'feedback': response.feedback, 'feedback_history': [response.feedback]}