import json

from github.review_comment_service import post_review_comment


def line_comment_agent(state):

    ai_comments = state["ai_review"]

    try:

        comments = json.loads(ai_comments)

    except Exception:

        print("Invalid JSON returned by Gemini")

        return {

            "comment_posted": False

        }

    findings = state["mapped_findings"]

    for comment in comments:

        finding = next(

            (

                item

                for item in findings

                if item["file"] == comment["file"]

                and item["line"] == comment["line"]

            ),

            None

        )

        if not finding:

            continue

        body = f"""
### {comment['severity']}

{comment['explanation']}

**Suggested Fix**

{comment['suggested_fix']}
"""

        try:

            post_review_comment(

                owner=state["owner"],

                repo=state["repo"],

                pr_number=state["pr_number"],

                commit_id=finding["commit_id"],

                path=finding["file"],

                line=finding["diff_line"],

                body=body

            )

        except Exception as e:

            print(e)

    return {

        "comment_posted": True

    }