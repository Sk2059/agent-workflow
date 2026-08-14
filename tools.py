def research_tool(topic: str) -> str:
    knowledge_base = {
        "ai agents": """
AI agents are systems that can reason, use tools, remember context,
and complete tasks. They are useful for automation, research,
customer support, project management, and workflow optimization.
""",

        "project management": """
AI can help project managers with planning, reporting, risk tracking,
meeting summaries, task prioritization, and stakeholder communication.
""",

        "rag": """
Retrieval-Augmented Generation (RAG) allows AI systems to retrieve
relevant external knowledge before generating an answer.
It can improve factual accuracy and reduce unsupported responses.
""",

        "customer support": """
AI agents can help customer support teams by answering common questions,
retrieving knowledge base articles, summarizing customer issues,
and escalating complex cases to human agents.
""",

        "marketing": """
AI agents can support marketing through content generation,
customer research, campaign analysis, personalization,
and workflow automation.
""",

        "cybersecurity": """
AI can support cybersecurity by detecting suspicious activity,
analyzing security events, identifying patterns,
and assisting with incident response.
""",

        "productivity": """
AI agents can improve productivity by organizing tasks,
summarizing information, automating repetitive work,
and helping users manage their workflows.
""",

        "business automation": """
AI agents can automate repetitive business workflows,
process information, generate reports, support customers,
and coordinate multi-step business operations.
""",
    }

    topic_lower = topic.lower().strip()

    for key, value in knowledge_base.items():
        if key in topic_lower:
            return value.strip()

    return(
        "NO_INFORMATION_FOUND: "
        "The local knowledge base does not contain information "
        "about this topic."
        )