"""
agent.py
---------
Sets up the LangChain agent that uses Gemini function calling to
decide which tool to use (calculator, web_search, get_weather) based on
the user's message.
"""

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from tools import ALL_TOOLS

SYSTEM_PROMPT = """You are a helpful AI assistant built for the AlgoHub
AI Agents & Automation Internship (Week 1 project).

You have access to three tools:
1. calculator - for any math calculation
2. web_search - for looking up current facts or information
3. get_weather - for checking the weather in a city

Always use a tool when the question needs one instead of guessing.
Be concise and clear in your final answer.
"""

def build_agent(model_name: str = "gemini-2.5-flash", temperature: float = 0):
    """
    Builds and returns a compiled LangChain agent (a StateGraph) ready
    to answer user queries via `.invoke({"messages": [...]})`.
    """
    # 🔒 SECURE: Fetch the key from environment variables instead of hardcoding it
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise EnvironmentError(
            "Missing GEMINI_API_KEY! Please ensure it is set in your .env file."
        )

    # Correct initialization using the modern LangChain Gemini package
    llm = ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
        api_key=api_key
    )

    agent = create_agent(
        model=llm,
        tools=ALL_TOOLS,
        system_prompt=SYSTEM_PROMPT,
    )
    return agent