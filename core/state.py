from typing import Optional, TypedDict, List, Literal, Annotated
import operator

class ResponseState(TypedDict):
    query: str
    response: str
    validated_output: Optional[str] = None  # FINAL answer

    evaluation: Literal["approved", "needs_improvement"]
    feedback: str
    
    iteration: int
    max_iteration: int #so that infinite loop na ho jaye

    response_history: Annotated[list[str], operator.add]
    feedback_history: Annotated[list[str], operator.add]

    # logs: List[str]
    logs : Annotated[List[str], operator.add]


