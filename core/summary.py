def summarize_text(state,llm):
    
   
    
    """
    Generation node: creates a summary of the input text.
    This can be plugged into ANY graph before the validation plugin.
    """

    prompt = f"""
Summarize the following text clearly and concisely:

Text:
{state['query']}

"""

    response = llm.invoke(prompt).content
    print("\n--- generation NODE ---")
    print("Query:", state["query"])
    print("Response of generation NODE:", response)

    return {
        "response": response
    }
