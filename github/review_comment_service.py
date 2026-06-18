import requests

from github.github_client import HEADERS


def post_review_comment(
    owner,
    repo,
    pr_number,
    commit_id,
    path,
    line,
    body
):

    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/comments"

    payload = {
        "body": body,
        "commit_id": commit_id,
        "path": path,
        "line": line,
        "side": "RIGHT"
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload
    )

    response.raise_for_status()

    return response.json()