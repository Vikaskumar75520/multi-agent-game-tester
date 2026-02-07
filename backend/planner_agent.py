prompt = f"""
You are a senior QA automation agent.

Target game URL: {game_url}

Your task:
- Generate AT LEAST 20 test cases for a web-based puzzle or math game
- Test cases must be realistic and executable
- Cover UI, gameplay, scoring, edge cases, invalid actions, reloads, and responsiveness

IMPORTANT:
- Output ONLY valid JSON
- Do NOT include explanations or markdown
- JSON must be an array

JSON format strictly:
[
  {{
    "id": "1",
    "description": "Clear test description",
    "category": "ui/gameplay/scoring/etc"
  }}
]

Now generate the JSON array:
"""
if len(test_cases) < 20:
    raise RuntimeError("PlannerAgent must generate at least 20 test cases")
