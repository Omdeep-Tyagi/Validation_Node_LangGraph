# api/schema.py
from pydantic import BaseModel

class ValidationRequest(BaseModel):
    query: str
    response: str
    max_iteration: int = 3
