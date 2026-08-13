from tools import research_tool

def log_step(step_name: str, content: str) -> None:
    print(f"\n--- {step_name} ---")
    print(content)

    
def think(user_topic:str) -> str:
    """Determine what the agent needs to do."""

    return (
        f"The user wants information about '{user_topic}'. "
        "I need to gather relevant information, review it, "
        "and create a structured summary."
    )



def act(user_topic:str) -> str:
    """Use the research tool."""

    tool_result = research_tool(user_topic)

    return tool_result

def observe(tool_result:str) -> str:
    """inspects what the tool returns"""

    if tool_result == "No exact information found.":
        return (
            "The research tool did not find exact information. "
            "A general response may be required."
        )

    return (
        "The research tool returned relevant information. "
        "The information can be used to construct the response."
    )

def respond(
    user_topic: str,
    thought: str,
    tool_result: str,
    observation: str,
) -> str:

    if tool_result == "No exact information found.":
        limitation = (
            "The local knowledge base does not contain specific "
            "information about this topic."
        )

        recommendation = (
            "Add the topic to the knowledge base or connect the "
            "agent to a real external information source."
        )

        use_cases = "A more advanced version could use web search or RAG."

    else:
        limitation = (
            "The response is based only on information available "
            "in the local knowledge base."
        )

        recommendation = (
            "Use this basic workflow as a foundation for adding "
            "real tools and an LLM."
        )

        use_cases = (
            "- Research assistance\n"
            "- Study assistance\n"
            "- Information retrieval\n"
            "- Knowledge-base lookup"
        )

    return f"""
        # AI Research Assistant

        ## Topic

        {user_topic}

        ## Summary

        {tool_result}

        ## Key Insights

        - The topic is relevant to modern AI workflows.
        - AI agents can automate multi-step tasks.
        - Tool usage allows agents to access additional information.
        - A structured workflow can improve agent performance.

        ## Practical Use Cases

        {use_cases}

        ## Limitations

        {limitation}

        ## Agent Observation

        {observation}

        ## Final Recommendation

        {recommendation}
        """.strip()

def run_agent():

    print("=" * 50)
    print("       WEEK 1 — AI RESEARCH ASSISTANT")
    print("=" * 50)

    user_topic = input("\nEnter a topic to research: ").strip()

    if not user_topic:
        print("Please enter a valid topic.")
        return

    try:
        # THINK
        thought = think(user_topic)
        log_step("THINK", thought)

        # ACT
        tool_result = act(user_topic)
        log_step("ACT - TOOL RESULT", tool_result)

        # OBSERVE
        observation = observe(tool_result)
        log_step("OBSERVE", observation)

        # RESPOND
        final_response = respond(
            user_topic,
            thought,
            tool_result,
            observation,
        )

        log_step("FINAL RESPONSE", final_response)

    except Exception as error:
        print("\nAgent error occurred.")
        print(f"Error: {error}")

if __name__ == "__main__":
    run_agent()

