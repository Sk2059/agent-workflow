# AI Research Agent

An LLM-powered single-agent system that uses tool calling to research topics from a local knowledge base and generate structured responses.

The project is built from scratch in Python to understand the fundamentals of AI agents before using frameworks such as LangChain or LangGraph.

---

## Overview

This project demonstrates how an LLM can act as an agent by:

1. Understanding a user's request
2. Deciding whether a tool is required
3. Selecting the appropriate tool
4. Generating tool arguments
5. Executing the tool through Python
6. Observing the tool result
7. Using the result to generate a final response

The core agent loop is:

```text
User
  ↓
LLM
  ↓
Tool Decision
  ↓
Tool Call
  ↓
Python Tool Execution
  ↓
Tool Result
  ↓
LLM
  ↓
Final Response