from dotenv import load_dotenv
load_dotenv()

# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from graphs.qa_graph import build_qa_graph
from graphs.summary_graph import build_summary_graph
from langchain_google_genai import ChatGoogleGenerativeAI
import os

def main():
    
# model = HuggingFaceEndpoint(
#     repo_id="mistralai/Mistral-7B-Instruct-v0.2",
#     task="text-generation"
# )

# llm = ChatHuggingFace(llm=model)

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )


    app = build_qa_graph(llm)
    app2=build_summary_graph(llm)

    initial_state = {
        # "query": "Explain why humans can breathe underwater without equipment.",
        "query": "what is google?",
        "response": "",
        "evaluation": "",
        "feedback": "",
        "iteration": 0,
        "max_iteration": 3
    }

    result = app2.invoke(initial_state)

    print("\n=== FINAL RESPONSE ===")
    print(result["response"])

if __name__ == "__main__":
    main()

