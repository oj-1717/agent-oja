import json

from llm.gemini_client import generate_review


def llm_review_agent(state):

    findings = state["mapped_findings"]

    prompt = f"""
You are a Senior Software Engineer.

Below are static analysis findings.

{json.dumps(findings, indent=2)}

Return ONLY valid JSON.

Format:

[
  {{
    "file":"orderservice.py",
    "line":4,
    "severity":"HIGH",
    "explanation":"Explain why this is dangerous.",
    "suggested_fix":"Provide a better alternative."
  }}
]

Return JSON only.
"""

    review = generate_review(prompt)

    return {

        "ai_review": review

    }