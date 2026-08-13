# Week 1 — Build Your First AI Agent

A beginner-friendly single-agent system built to understand the fundamentals of AI agents and tool-based workflows.

## Overview

This project implements a simple AI Research Assistant that follows the:

Think → Act → Observe → Respond

agent loop.

The agent accepts a research topic, determines what information it needs, uses a custom knowledge-base tool, observes the returned information, and generates a structured response.

## Agent Architecture

User
 ↓
Think
 ↓
Act → Research Tool
 ↓
Observe
 ↓
Respond
 ↓
Final Answer

## Features

- Single-agent architecture
- Think → Act → Observe → Respond loop
- Custom research tool
- Local knowledge base
- Structured responses
- Input validation
- Basic error handling
- Basic logging

## Technology

- Python
- Custom Python tools
- Local knowledge base

## Project Structure

week1-first-ai-agent/
│
├── main.py
├── tools.py
├── README.md
├── requirements.txt
└── examples.md

## How It Works

1. The user provides a topic.
2. The agent analyzes the task.
3. The agent calls the research tool.
4. The agent observes the tool result.
5. The agent generates a structured response.

## Example

Input:

AI agents

The agent retrieves relevant information from the knowledge base and produces a structured research response.

## Current Limitations

This first version uses a local knowledge base rather than an external LLM or real-world information source.

The current implementation is intentionally simple and focuses on understanding the fundamental agent loop.

## Future Improvements

- Integrate an LLM
- Add real web search
- Add file processing
- Add RAG
- Add vector database retrieval
- Add long-term memory
- Add multiple tools
- Add a user interface

## Learning Objective

The goal of this project is to understand how an AI agent can:

- Understand a goal
- Decide what action to take
- Use a tool
- Observe the tool result
- Produce a useful final response