import time
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from plugins.validation_plugin import build_validation_plugin

from core.state import ResponseState
from api.schema import ValidationRequest
from langchain_google_genai import ChatGoogleGenerativeAI
import os

app = FastAPI()
validation_app = None #This will hold our validation graph instance #“This graph lives for the lifetime of the server”


#This runs once, when the server starts.
@app.on_event("startup")
def startup():
    global validation_app

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("GOOGLE_API_KEY not set")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.0,
        google_api_key=api_key,
    )

    validation_app = build_validation_plugin(llm)
    # print(type(validation_app))


# @app.post("/validate")
# def validate(state: ResponseState):
#     result = validation_app.invoke(state.dict())
#     return result
# Accepts JSON
# Validates schema via Pydantic
# Converts JSON → ResponseState

@app.get("/")
def health():
    return {"status": "running"}

@app.post("/validate")
def validate(req: ValidationRequest):
    start = time.time()
    state = ResponseState(
        query=req.query,
        response=req.response,
        iteration=0,
        max_iteration=req.max_iteration,
        evaluation="needs_improvement",
        feedback="",
        response_history=[],
        feedback_history=[],
        logs=[]
    )
   

    #return validation_app.invoke(state)
    result = validation_app.invoke(state)
    print("⏱ Validation time:", time.time() - start)

    return {
        "validated_output": result["validated_output"],
        # "evaluation": result["evaluation"],
        # "feedback": result["feedback"],
        "traces": {
            "user_query": req.query,
            "user_response": req.response,
            "iterations": result["iteration"],
            "response_history": result["response_history"],
            "feedback_history": result["feedback_history"],
            "logs": result["logs"],
       }
   }
