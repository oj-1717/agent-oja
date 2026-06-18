import requests

from github.github_client import HEADERS


def get_pr_files(owner, repo, pr_number):

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/pulls/{pr_number}/files"
    )

    response = requests.get(
        url,
        headers=HEADERS
    )

    response.raise_for_status()

    return response.json()