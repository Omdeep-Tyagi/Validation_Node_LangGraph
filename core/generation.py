def generate_response(state,llm):
   
    
    """
    Generic generation node.
    Takes a query from state and produces an LLM response.
    """

    prompt = f"""
Answer the following query clearly and accurately.

Query:
{state['query']}
"""

    response = llm.invoke(prompt).content
    print("\n--- generation NODE ---")
    print("Query:", state["query"])
    print("Response of generation NODE:", response)

    return {
        "response": response
    }
