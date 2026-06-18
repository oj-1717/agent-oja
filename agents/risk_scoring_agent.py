SEVERITY_SCORE = {

    "CRITICAL": 10,

    "ERROR": 9,

    "HIGH": 8,

    "WARNING": 6,

    "MEDIUM": 5,

    "LOW": 3,

    "INFO": 1

}


def risk_scoring_agent(state):

    findings = state["merged_findings"]

    for finding in findings:

        severity = finding.get(
            "severity",
            "INFO"
        ).upper()

        finding["score"] = SEVERITY_SCORE.get(
            severity,
            1
        )

    findings.sort(

        key=lambda finding: finding["score"],

        reverse=True

    )

    return {

        "scored_findings": findings

    }