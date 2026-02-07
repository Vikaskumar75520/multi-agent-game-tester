from playwright.sync_api import sync_playwright
import os


def execute_basic_game_test(game_url: str):
    os.makedirs("reports/screenshots", exist_ok=True)

    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            # Test 1: Page loads
            page.goto(game_url, timeout=60000)
            results.append({
                "test_name": "Game page loads",
                "status": "PASS"
            })

            # Test 2: Screenshot capture
            screenshot_path = "reports/screenshots/game_loaded.png"
            page.screenshot(path=screenshot_path)
            results.append({
                "test_name": "Screenshot captured",
                "status": "PASS",
                "evidence": screenshot_path
            })

            # Test 3: Page title exists
            title = page.title()
            if title:
                results.append({
                    "test_name": "Page title exists",
                    "status": "PASS",
                    "details": title
                })
            else:
                results.append({
                    "test_name": "Page title exists",
                    "status": "FAIL"
                })

        except Exception as e:
            results.append({
                "test_name": "Execution error",
                "status": "FAIL",
                "error": str(e)
            })

        finally:
            browser.close()

    return results
