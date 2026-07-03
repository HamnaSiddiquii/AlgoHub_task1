# AlgoHub Week 1 — AI Agent with Tool Use

**Program:** AlgoHub AI Agents & Automation Internship
**Week:** 1 — Intro to AI Agents & Tool Use
**Deploy target:** Streamlit App

## Project Overview

This project is a beginner-level AI agent that uses **function calling**
to decide which tool to use based on a user's natural-language question.
The agent has three tools available:

| Tool | Purpose | API used |
|------|---------|----------|
| Calculator | Evaluates math expressions | Local (safe AST evaluator) |
| Web Search | Looks up current information | DuckDuckGo (`ddgs`, no API key) |
| Weather | Gets current weather for a city | Open-Meteo (free, no API key) |

The agent is built with **LangChain's tool-calling agent** on top of an
OpenAI model, and served through a **Streamlit** chat interface.

## Folder Structure

```
week1-agent/
├── app.py           # Streamlit front-end / chat UI
├── agent.py          # LangChain agent + LLM setup
├── tools.py           # Calculator, Search, and Weather tool definitions
├── requirements.txt   # Python dependencies
├── .env.example        # Template for your API key
└── README.md
```

## Installation Guide

1. Clone this repository and move into the folder:
   ```bash
   git clone <your-repo-url>
   cd week1-agent
   ```

2. (Recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS/Linux
   venv\Scripts\activate         # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up your API key:
   - Copy `.env.example` to `.env`
   - Add your OpenAI key:
     ```
     OPENAI_API_KEY=sk-your-key-here
     ```

5. Run the app:
   ```bash
   streamlit run app.py
   ```

6. Your browser will open automatically at `http://localhost:8501`.

## Dataset Information

No dataset is used in this project — Week 1 is focused on agent
architecture and tool use, not data. (Per program policy, datasets for
later weeks must be independently sourced by the intern.)

## How It Works

1. The user types a question in the Streamlit chat box.
2. The question is sent to a LangChain **tool-calling agent** wrapped
   around an google ai studio chat model.
3. The LLM decides — via function calling — whether it needs the
   calculator, web search, or weather tool (or none at all).
4. The selected tool runs, and its result is passed back to the LLM.
5. The LLM produces a final natural-language answer, shown in the chat.

## Example Queries to Try

- "What's 45 * (12 + 8)?"
- "What's the weather in Karachi right now?"
- "Search for the latest developments in AI agents"

## Results & Screenshots

*(Add screenshots of your running app here before submission — e.g. a
screenshot of the calculator answering a math question, one of the
weather tool responding, and one of the search tool responding.)*

## Deployment

Deployed live at: `https://algoapptask1-j3qfdme4szmzgxog6cmtff.streamlit.app/`

## Tech Stack

- Python
- LangChain (tool-calling agent, function calling)
- Gemini-2.5-flash
- Streamlit
- DuckDuckGo Search (`ddgs`)
- Open-Meteo API

## Notes

- The calculator uses a restricted AST-based evaluator instead of raw
  `eval()` for safety.
- Both the search and weather tools use free APIs, so no extra API keys
  are needed beyond your LLM provider key.
