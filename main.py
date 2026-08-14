import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from tools import research_tool

# Configuration

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY is not configured.")


client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
)

# Agent Configuration

MODEL = "openrouter/free"

SYSTEM_PROMPT = """
You are an AI Research Assistant.

Your job is to answer research questions using the available
research tool.

IMPORTANT RULES:

1. When a user asks about a factual research topic, use the
   research_tool before answering.

2. The research_tool is the authoritative information source
   for this agent.

3. If the research_tool returns useful information, base your
   answer on that information.

4. If the research_tool returns:
   "No exact information found."
   DO NOT use your own pretrained knowledge to answer the topic.

5. When no information is found, clearly tell the user that
   the local knowledge base does not contain information about
   the requested topic.

6. Never pretend that you searched the internet.

7. Never invent information from the research tool.

8. Be concise, clear, and honest about limitations.
"""

# Tool Definition


tools = [
    {
        "type": "function",
        "function": {
            "name": "research_tool",
            "description": (
                "Retrieve information about a research topic "
                "from the local knowledge base."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {
                        "type": "string",
                        "description": (
                            "The research topic the user wants "
                            "information about."
                        ),
                    }
                },
                "required": ["topic"],
            },
        },
    }
]


# Logging


def log_step(step_name: str, content) -> None:
    print(f"\n--- {step_name} ---")
    print(content)

# Tool Execution


def execute_tool(tool_name: str, arguments: dict) -> str:
    """
    Execute the tool requested by the LLM.
    """

    if tool_name == "research_tool":
        topic = arguments.get("topic")

        if not topic:
            return "Error: topic argument is required."

        return research_tool(topic)

    return f"Error: Unknown tool '{tool_name}'."


# LLM Request


def call_llm(messages):
    """
    Send the current conversation to the LLM.
    """

    return client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
    )


# Agent Loop


def run_agent(user_input: str) -> str:
    """
    Run the LLM-powered agent.

    Flow:

    User
       ↓
    LLM
       ↓
    Tool Call?
      / \
    Yes  No
     ↓    ↓
    Tool  Final Answer
     ↓
    Tool Result
     ↓
    LLM
     ↓
    Final Answer
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": user_input,
        },
    ]

    max_iterations = 5

    for iteration in range(max_iterations):

        log_step(
            "LLM THINKING",
            f"Agent iteration {iteration + 1}",
        )

        response = call_llm(messages)

        assistant_message = response.choices[0].message

        
        # Add the assistant's response to conversation history
       

        messages.append(
            {
                "role": "assistant",
                "content": assistant_message.content,
                "tool_calls": (
                    assistant_message.tool_calls
                    if assistant_message.tool_calls
                    else None
                ),
            }
        )

       
        # Check whether the LLM requested a tool
        

        if assistant_message.tool_calls:

            log_step(
                "ACT - TOOL CALL",
                assistant_message.tool_calls,
            )

            for tool_call in assistant_message.tool_calls:

                tool_name = tool_call.function.name

                try:
                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                except json.JSONDecodeError:
                    tool_result = (
                        "Error: The model provided invalid "
                        "tool arguments."
                    )

                    log_step(
                        "TOOL ERROR",
                        tool_result,
                    )

                else:
                    log_step(
                        "TOOL ARGUMENTS",
                        arguments,
                    )

                    tool_result = execute_tool(
                        tool_name,
                        arguments,
                    )

                    log_step(
                        "OBSERVE - TOOL RESULT",
                        tool_result,
                    )

                
                # Send tool result back to the LLM
                

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": tool_name,
                        "content": tool_result,
                    }
                )

            # Continue the agent loop.
            # The LLM now receives the tool result.
            continue

        
        # No tool requested → final answer
       

        final_answer = assistant_message.content

        log_step(
            "FINAL RESPONSE",
            final_answer,
        )

        return final_answer

    return (
        "The agent reached the maximum number of iterations "
        "without producing a final response."
    )



# Application Entry Point


def main():

    print("=" * 60)
    print("             LLM-POWERED AI AGENT")
    print("=" * 60)

    user_input = input("\nYou: ").strip()

    if not user_input:
        print("Please enter a valid request.")
        return

    try:

        run_agent(user_input)

    except Exception as error:

        print("\nAgent error occurred.")
        print(f"Error: {error}")


if __name__ == "__main__":
    main()