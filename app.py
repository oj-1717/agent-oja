from fastapi import FastAPI
from pydantic import BaseModel

from graph.workflow import build_graph


app = FastAPI()

graph = build_graph()



class PRReviewRequest(BaseModel):

    owner: str
    repo: str
    pr_number: int


@app.get("/")
def home():

    return {
        "message": "AI Code Review Agent Running"
    }


@app.post("/review-pr")
def review_pr(request: PRReviewRequest):

    result = graph.invoke(

        {
            

            "owner": request.owner,

            "repo": request.repo,

            "pr_number": request.pr_number,

            "files": [],
            
            "language_map": {},

            "bandit_findings": [],

            "ruff_findings": [],
            "mapped_findings": [],

            "line_comments": [],

            "merged_findings": [],

            "semgrep_findings": [],

            "scored_findings": [],

            "final_review": "",

            "ai_review": "",

            "comment_posted": False

        }

    )

    return {

        "status": "Review Completed",

        "comment_posted": result["comment_posted"],

        "review": result["ai_review"]

    }