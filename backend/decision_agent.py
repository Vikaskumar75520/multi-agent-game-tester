def decide(results):
    """
    DecisionAgent decides overall PASS/FAIL
    based on individual test results.
    """

    failed_tests = [t for t in results if t["status"] != "PASS"]

    if not failed_tests:
        return {
            "overall_status": "PASS",
            "reason": "All planned tests passed successfully"
        }

    return {
        "overall_status": "FAIL",
        "reason": f"{len(failed_tests)} test(s) failed",
        "failed_tests": [
            {"test_id": t["test_id"], "test_name": t["test_name"]}
            for t in failed_tests
        ]
    }
