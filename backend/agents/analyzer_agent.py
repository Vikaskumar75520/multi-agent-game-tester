def analyze_results(run1, run2):
    analysis = []
    reproducible = True

    for t1, t2 in zip(run1, run2):
        if t1["status"] == t2["status"]:
            analysis.append({
                "test_name": t1["test_name"],
                "status": t1["status"],
                "reproducible": True
            })
        else:
            reproducible = False
            analysis.append({
                "test_name": t1["test_name"],
                "status": "FLAKY",
                "reproducible": False,
                "details": "Result changed across runs"
            })

    return {
        "reproducible": reproducible,
        "analysis": analysis
    }
