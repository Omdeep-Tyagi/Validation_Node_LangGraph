from typing import TypedDict, List, Literal, Annotated
import operator

class ResponseState(TypedDict):
    query: str
    response: str

    evaluation: Literal["approved", "needs_improvement"]
    feedback: str
    iteration: int
    max_iteration: int #so that infinite loop na ho jaye

    response_history: Annotated[list[str], operator.add]
    feedback_history: Annotated[list[str], operator.add]

