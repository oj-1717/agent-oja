from github.fetch_pr import get_pr_files

files = get_pr_files(
    "oj-1717",
    "clone-repo",
    1
)

print(files)