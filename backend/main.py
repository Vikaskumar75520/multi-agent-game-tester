from fastapi import FastAPI
import json

# Planner Agent
from backend.agents.planner_agent import generate_test_plan

# Ranker Agent
from backend.agents.ranker_agent import rank_tests

# Executor (already exists / placeholder)
from backend.open_game import open_game

app = FastAPI()


# ---------------- HEALTH CHECK ----------------
@app.get("/")
def health_check():
    return {"status": "Multi-Agent Game Tester Running"}


# ---------------- PLAN TESTS ----------------
@app.post("/plan")
def plan_tests():
    game_url = "https://play.ezygamers.com/"

    # 1. Generate 20+ candidate tests using PlannerAgent
    full_plan = generate_test_plan(game_url)

    # Save all generated tests
    with open("test_plan.json", "w", encoding="utf-8") as f:
        json.dump(full_plan, f, indent=4)

    # 2. Rank and select top 10 tests using RankerAgent
    top_10_tests = rank_tests(full_plan, top_k=10)

    # Save top 10 tests
    with open("top_10_tests.json", "w", encoding="utf-8") as f:
        json.dump(top_10_tests, f, indent=4)

    return {
        "total_generated": len(full_plan),
        "top_selected": len(top_10_tests),
        "top_10_tests": top_10_tests
    }


# ---------------- RUN TESTS ----------------
@app.post("/run")
def run_tests():
    """
    Executes browser-based tests (currently basic execution).
    Will be extended by ExecutorAgent.
    """
    result = open_game()

    # Save execution report
    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

    return result
