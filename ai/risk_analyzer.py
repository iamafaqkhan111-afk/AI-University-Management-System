
def analyze_deployment_risk(
    changed_files,
    failed_tests,
    previous_deployment_failures
):
    risk_score = 0

    if "app.py" in changed_files:
        risk_score += 30

    if failed_tests > 0:
        risk_score += 40

    if previous_deployment_failures > 0:
        risk_score += 30

    if risk_score >= 60:
        risk = "HIGH"
    elif risk_score >= 30:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "risk_score": risk_score,
        "risk_level": risk
    }


if __name__ == "__main__":
    result = analyze_deployment_risk(
        ["app.py"], 0, 0
    )

    print("Deployment Risk:", result)
