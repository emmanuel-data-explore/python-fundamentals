"""
Project 05 - AI Automation System (Tool Calling + Agents)
---------------------------------------------------------
A tiny, crystal-clear AI Agent that chooses and runs Python tools!
Works in Offline Demo Mode out of the box, or with GEMINI_API_KEY.

Run: python ai_automation.py
"""

import json
import os
from datetime import datetime
from pathlib import Path

NOTES_FILE = Path(__file__).parent / "agent_notes.txt"


# --- 1. DEFINE TOOLS (Normal Python functions) ---
def get_current_time():
    """Returns the current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def calculate(expression: str):
    """Safely evaluates a basic math expression like '25 * 4'."""
    allowed = set("0123456789+-*/(). ")
    if not set(expression).issubset(allowed):
        return "Error: Only basic math characters allowed."
    return str(eval(expression))


def save_note(text: str):
    """Saves a short note to agent_notes.txt."""
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return f"Saved note: '{text}'"


TOOLS = {
    "get_current_time": get_current_time,
    "calculate": calculate,
    "save_note": save_note,
}


# --- 2. SIMPLE AGENT ROUTER ---
def run_agent(user_request: str):
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        try:
            from google import genai
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_request,
                config={"tools": [get_current_time, calculate, save_note]},
            )
            return response.text
        except Exception as exc:
            print(f"[Offline fallback: {exc}]")

    # Offline Rule-Based Tool-Calling Demo
    req = user_request.lower()
    if "time" in req or "date" in req:
        return f"Tool [get_current_time] -> {TOOLS['get_current_time']()}"
    if "calc" in req or any(op in req for op in ["+", "-", "*", "/"]):
        expr = "".join(ch for ch in user_request if ch in "0123456789+-*/(). ")
        return f"Tool [calculate] -> {TOOLS['calculate'](expr.strip())}"
    if "note" in req or "save" in req:
        return f"Tool [save_note] -> {TOOLS['save_note'](user_request)}"
    return "Try asking: 'What is the time?', 'Calculate 45 * 12', or 'Save note: Learn Python'"


if __name__ == "__main__":
    print("=== DEVFORGE AI Automation Agent ===")
    print("Examples: 'What is the time?' | 'Calculate 12 * 8' | 'Save note: Finish Topic 1'")
    prompt = input("\nTell the agent what to do: ").strip() or "Calculate 25 * 4"
    print("\nAgent Output:", run_agent(prompt))
