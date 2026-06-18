def merge_findings_agent(state):

    merged = []

    seen = set()

    findings = []

    findings.extend(
        state.get("semgrep_findings", [])
    )

    findings.extend(
        state.get("bandit_findings", [])
    )

    findings.extend(
        state.get("ruff_findings", [])
    )

    for finding in findings:

        key = (

            finding["file"],

            finding.get("line"),

            finding["message"]

        )

        if key in seen:
            continue

        seen.add(key)

        merged.append(finding)

    return {

        "merged_findings": merged

    }