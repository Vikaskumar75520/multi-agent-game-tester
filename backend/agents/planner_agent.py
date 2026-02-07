import requests
import json
import re


def extract_json_array(text: str):
    match = re.search(r"\[\s*{.*}\s*\]", text, re.DOTALL)
    if not match:
        return None
    return match.group(0)


def fallback_test_plan():
    """
    Fallback planner so the system NEVER fails.
    This is critical for demos and interviews.
    """
    return [
        {"id": 1, "description": "Verify game loads successfully", "category": "ui"},
        {"id": 2, "description": "Verify puzzle grid is visible", "category": "gameplay"},
        {"id": 3, "description": "Verify numbers can be selected", "category": "interaction"},
        {"id": 4, "description": "Verify correct match increases score", "category": "score"},
        {"id": 5, "description": "Verify incorrect match shows feedback", "category": "gameplay"},
        {"id": 6, "description": "Verify restart button resets game", "category": "restart"},
        {"id": 7, "description": "Verify level completion advances stage", "category": "levels"},
        {"id": 8, "description": "Verify timer countdown works", "category": "timer"},
        {"id": 9, "description": "Verify game over screen appears", "category": "gameplay"},
        {"id": 10, "description": "Verify UI is responsive", "category": "ui"},
        {"id": 11, "description": "Verify multiple rounds can be played", "category": "gameplay"},
        {"id": 12, "description": "Verify score persists during session", "category": "score"},
        {"id": 13, "description": "Verify invalid input is ignored", "category": "interaction"},
        {"id": 14, "description": "Verify sound toggle works", "category": "ui"},
        {"id": 15, "description": "Verify hints work if available", "category": "gameplay"},
        {"id": 16, "description": "Verify pause/resume works", "category": "gameplay"},
        {"id": 17, "description": "Verify game does not freeze on fast clicks", "category": "stability"},
        {"id": 18, "description": "Verify score resets on new game", "category": "score"},
        {"id": 19, "description": "Verify level restart works", "category": "restart"},
        {"id": 20, "description": "Verify game handles rapid inputs gracefully", "category": "stability"}
    ]


def generate_test_plan(game_url: str):
    prompt = f"""
Generate 20 test cases for a web-based puzzle or math game.

Return ONLY a JSON array.
No text. No explanation.

Each item must have:
id, description, category
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "phi",
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "stream": False
            },
            timeout=120
        )

        content = response.json()["message"]["content"].strip()
        json_text = extract_json_array(content)

        if json_text:
            return json.loads(json_text)

        print("⚠️ LLM returned non-JSON. Using fallback planner.")
        return fallback_test_plan()

    except Exception as e:
        print("⚠️ PlannerAgent failed. Using fallback planner.")
        print("Error:", e)
        return fallback_test_plan()
