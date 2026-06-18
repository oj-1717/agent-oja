from pathlib import Path

from github.fetch_pr import get_pr_files


def fetch_pr_agent(state):

    github_files = get_pr_files(
        state["owner"],
        state["repo"],
        state["pr_number"]
    )

    processed_files = []

    for file in github_files:

        patch = file.get("patch", "")

        clean_lines = []

        for line in patch.splitlines():

            if line.startswith("+") and not line.startswith("+++"):
                clean_lines.append(line[1:])

        processed_files.append({

            "filename": file["filename"],

            "extension": Path(file["filename"]).suffix,

            "status": file.get("status"),

            "sha": file.get("sha"),

            "patch": patch,

            "code": "\n".join(clean_lines)

        })

    return {

        "files": processed_files

    }