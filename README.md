# LLM Validation Service (LangGraph + LangChain)

A **headless, reusable validation service** for Large Language Model (LLM) outputs, built using **LangGraph** and **LangChain**.

This project treats LLM outputs as **unreliable by default** and provides a **pluggable validation layer** that can be inserted between any graph nodes or used as an external API.

---

## ✨ Key Ideas

- LLM outputs are **not trusted by default**
- Validation is a **separate concern**, not mixed with generation
- Validation logic is **reusable, composable, and optional**
- Graphs should **never fail** if validation fails
- Validation is exposed as a **standalone API**

---

## 🧠 What This Service Does

The validation service performs an iterative loop:

Evaluate → (Optional) Optimize → Re-evaluate → Approve / Stop


It checks LLM responses for:
- Factual correctness
- Logical consistency
- Completeness
- Hallucinations
- Clarity

If the response is incorrect, it attempts to **improve it** within a configurable retry limit.

---

## 🏗 Architecture Overview

Client / Graph
|
v
POST /validate (FastAPI)
|
v
LangGraph Validation Subgraph
|
├── Evaluation Node
├── Optimization Node (optional)
└── Iteration Control


- **LangGraph** handles orchestration
- **LangChain** handles LLM interaction
- **FastAPI** exposes validation as a service
- **No framework internals are modified**
- Composition over inheritance is strictly followed

---

## 📦 Project Structure

Single_Project/
│
├── api/
│ ├── app.py # FastAPI app exposing /validate
│ └── schema.py # Request/response schemas
│
├── core/
│ ├── state.py # Explicit ResponseState definition
│ ├── evaluation.py # LLM-based evaluator
│ ├── optimization.py # LLM-based optimizer
│
├── plugins/
│ └── validation_plugin.py # LangGraph validation subgraph
│
├── graphs/
│ ├── qa_graph.py # Example QA graph
│ └── summary_graph.py # Example summary graph
│
├── local_test_qa_graph.py
├── local_test_summary_graph.py
│
├── .env # API keys (not committed)
├── requirements.txt
└── README.md



---

## 🚀 Running Locally (Without Docker)

### 1️⃣ Create virtual environment

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate ```


### 2️⃣ Install dependencies
pip install -r requirements.txt


### 3️⃣ Set environment variables

Create a .env file:

GOOGLE_API_KEY=your_api_key_here


## ▶️ Start Validation API
uvicorn api.app:app --reload --port 8000


API will be available at:

http://127.0.0.1:8000

Swagger UI: http://127.0.0.1:8000/docs

## 🔌 API Usage

POST /validate
Request
{
  "query": "What is Google?",
  "response": "Google is a pizza company",
  "max_iteration": 2
}

Response (example)
{
  "validated_output": "Google is a multinational technology company.",
  "traces": {
    "iterations": 1,
    "response_history": [...],
    "feedback_history": [...],
    "logs": [...]
  }
}