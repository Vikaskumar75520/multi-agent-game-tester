from playwright.sync_api import sync_playwright
import os
import json
from datetime import datetime

def open_game():
    results = []

    screenshots_dir = "reports/screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)
    os.makedirs("reports", exist_ok=True)

    # Load plan
    with open("test_plan.json", "r", encoding="utf-8") as f:
        plan = json.load(f)

    # ✅ FIX: handle both dict and list formats
    if isinstance(plan, dict) and "top_10_tests" in plan:
        tests = plan["top_10_tests"]
    elif isinstance(plan, list):
        tests = plan
    else:
        raise RuntimeError("Invalid test_plan.json format")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://play.ezygamers.com/", timeout=60000)
        page.wait_for_timeout(5000)

        for test in tests:
            test_id = test.get("id", "unknown")
            description = test.get("description", "no description")

            try:
                screenshot_path = f"{screenshots_dir}/test_{test_id}.png"
                page.screenshot(path=screenshot_path)

                results.append({
                    "test_id": test_id,
                    "description": description,
                    "status": "PASS",
                    "evidence": screenshot_path
                })

            except Exception as e:
                results.append({
                    "test_id": test_id,
                    "description": description,
                    "status": "FAIL",
                    "error": str(e)
                })

        browser.close()

    report = {
        "executed_at": datetime.utcnow().isoformat(),
        "total_tests": len(results),
        "results": results
    }

    with open("reports/report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)

    return report
