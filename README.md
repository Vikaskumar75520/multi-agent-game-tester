# Multi-Agent Game Tester – POC

## Overview
This project is a **Proof of Concept (POC)** for a **multi-agent automated game testing system**
built as part of an intern assignment.

The system uses **agent-based architecture** to:
- Plan test cases using a local LLM
- Rank and select the most relevant tests
- Execute tests in a real browser
- Capture artifacts
- Validate reproducibility
- Generate a structured test report

Target game example:
https://play.ezygamers.com/

---

## Architecture

### Agents Used

1. **PlannerAgent**
   - Uses a local LLM (Ollama + phi)
   - Generates 20 candidate test cases for a given game URL
   - Includes fallback logic for robustness

2. **RankerAgent**
   - Scores and ranks generated tests
   - Selects the top 10 most relevant tests

3. **ExecutorAgent**
   - Uses Playwright for browser automation
   - Opens the game URL
   - Executes representative test checks
   - Captures screenshots as artifacts

4. **AnalyzerAgent**
   - Re-runs tests to verify reproducibility
   - Detects flaky behavior
   - Produces triage notes

---

## Tech Stack

- **Backend:** FastAPI (Python)
- **Browser Automation:** Playwright
- **LLM:** Ollama (local) using phi model
- **Frontend:** Minimal HTML + JavaScript
- **Reports:** JSON-based structured output

---

## Project Structure


---

## How to Run

### 1. Create virtual environment
```bash
python -m venv venv
