# AI Research Agent

A tool-using AI research assistant built with Python, LangChain, Groq, and Tavily.

## Overview

This project demonstrates how an AI agent can use an external tool to search the web for current information and then summarize the results for the user.

The agent uses Groq's GPT-OSS 20B model as the language model and Tavily as the web search tool.

## Features

- Natural-language question answering
- Web search using Tavily
- Tool calling with LangChain
- Agent-based decision making
- Summarization of search results
- Secure API key management using environment variables

## Technologies

- Python 3.12
- LangChain
- LangChain-Groq
- Groq GPT-OSS 20B
- Tavily
- python-dotenv

## How It Works

```text
User Question
      ↓
   AI Agent
      ↓
   Groq LLM
      ↓
Decides whether web search is needed
      ↓
   Tavily Search
      ↓
 Search Results
      ↓
   Groq LLM
      ↓
 Final Answer
