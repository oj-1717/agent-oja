from typing import TypedDict


class ReviewState(TypedDict):

    owner: str
    repo: str
    pr_number: int

    files: list

    language_map: dict

    merged_findings: list

    mapped_findings: list

    scored_findings: list

    line_comments: list

    final_review: str

    ai_review: str

    comment_posted: bool