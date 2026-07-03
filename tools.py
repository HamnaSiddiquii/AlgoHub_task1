"""
tools.py
---------
Defines the three tools for the Week 1 agent:
1. Calculator
2. Web Search (DuckDuckGo - no API key needed)
3. Weather (Open-Meteo - no API key needed)

Each tool is wrapped with LangChain's @tool decorator so it can be
registered with the agent and called via function calling.
"""

import ast
import operator
import requests
from langchain.tools import tool


# ---------------------------------------------------------------------
# 1. CALCULATOR TOOL
# ---------------------------------------------------------------------
# We avoid raw eval() for security reasons and instead use a restricted
# AST-based evaluator that only allows basic arithmetic.

_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def _safe_eval(node):
    if isinstance(node, ast.Constant):  # numbers
        return node.value
    if isinstance(node, ast.BinOp):
        op_type = type(node.op)
        if op_type not in _ALLOWED_OPERATORS:
            raise ValueError(f"Operator {op_type} not allowed")
        return _ALLOWED_OPERATORS[op_type](_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp):
        op_type = type(node.op)
        if op_type not in _ALLOWED_OPERATORS:
            raise ValueError(f"Operator {op_type} not allowed")
        return _ALLOWED_OPERATORS[op_type](_safe_eval(node.operand))
    raise ValueError("Unsupported expression")


@tool
def calculator(expression: str) -> str:
    """Evaluate a basic math expression, e.g. '12 * (3 + 4)'.
    Supports +, -, *, /, %, ** and parentheses. Use this whenever the
    user asks for a calculation, sum, product, percentage, etc."""
    try:
        parsed = ast.parse(expression, mode="eval").body
        result = _safe_eval(parsed)
        return f"The result of '{expression}' is {result}"
    except Exception as e:
        return f"Could not evaluate expression '{expression}': {e}"


# ---------------------------------------------------------------------
# 2. WEB SEARCH TOOL (DuckDuckGo - free, no API key)
# ---------------------------------------------------------------------
from ddgs import DDGS


@tool
def web_search(query: str) -> str:
    """Search the web for current information, facts, or anything the
    agent doesn't already know. Returns a short summary of top results."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=4))
        if not results:
            return "No search results found."
        formatted = []
        for r in results:
            title = r.get("title", "")
            body = r.get("body", "")
            href = r.get("href", "")
            formatted.append(f"- {title}: {body} ({href})")
        return "\n".join(formatted)
    except Exception as e:
        return f"Search failed: {e}"


# ---------------------------------------------------------------------
# 3. WEATHER TOOL (Open-Meteo - free, no API key)
# ---------------------------------------------------------------------
@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city name, e.g. 'Karachi'."""
    try:
        # Step 1: geocode the city name to lat/lon
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_res = requests.get(geo_url, params={"name": city, "count": 1}, timeout=10)
        geo_data = geo_res.json()

        if not geo_data.get("results"):
            return f"Could not find location: {city}"

        location = geo_data["results"][0]
        lat, lon = location["latitude"], location["longitude"]
        resolved_name = location.get("name", city)
        country = location.get("country", "")

        # Step 2: fetch current weather for that lat/lon
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_res = requests.get(
            weather_url,
            params={"latitude": lat, "longitude": lon, "current_weather": True},
            timeout=10,
        )
        weather_data = weather_res.json()
        current = weather_data.get("current_weather", {})

        if not current:
            return f"Weather data unavailable for {city}."

        temp = current.get("temperature")
        wind = current.get("windspeed")
        return (
            f"Current weather in {resolved_name}, {country}: "
            f"{temp}°C, wind speed {wind} km/h."
        )
    except Exception as e:
        return f"Could not fetch weather for {city}: {e}"


# Convenience list to import into the agent
ALL_TOOLS = [calculator, web_search, get_weather]
