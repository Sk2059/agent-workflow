from tools import research_tool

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
        user_topic:str,
        thought : str,
        tool_result : str ,
        observation :str ,
) -> str :
    """Generate the final structured response."""

    
    return f"""
        # AI Research Assistant

        ## Topic

        {user_topic}

        ## Summary

        {tool_result}

        ## Key Insights

        - The topic is relevant to modern AI workflows.
        - AI agents can automate multi-step tasks.
        - Tool usage allows an agent to access additional information.
        - A structured workflow can improve the usefulness of the response.

        ## Observation

        {observation}

        ## Recommendation

        Start with a focused goal, use an appropriate tool,
        and produce a predictable output format.
        """.strip()


def run_agent():

    print("=" * 50)
    print("       WEEK 1 — AI RESEARCH ASSISTANT")
    print("=" * 50)

    user_topic = input("\nEnter a topic to research: ").strip()

    if not user_topic:
        print("Please enter a valid topic.")
        return

    # THINK
    thought = think(user_topic)

    # ACT
    tool_result = act(user_topic)

    # OBSERVE
    observation = observe(tool_result)

    # RESPOND
    final_response = respond(
        user_topic,
        thought,
        tool_result,
        observation,
    )

    print("\n" + final_response)

if __name__ == "__main__":
    run_agent()

